.. _parallelization:

Parallelization
=============================================================================

This page describes how Meso-NH is parallelized, from a developer's point of view: how the domain is
distributed over MPI processes, which routines must be called when you write or modify a routine,
and the rules to follow so that the code gives the same results whatever the number of processes.

.. contents::
   :local:
   :depth: 2

Overview
*****************************************************************************

Meso-NH uses a distributed-memory parallelization based on MPI, with a **2D horizontal domain
decomposition**: the horizontal domain is split into rectangular sub-domains (vertical columns), one per
MPI process. The vertical dimension is never split in the model itself (it is only split temporarily
inside the pressure solver, see :ref:`parallel_pressure_solver`).

All communications are hidden behind an interface library located in :file:`src/MNH/parallel`.
Developers should never need to call MPI directly for halo exchanges or global operations: use the
routines of this library instead. Most of them are available through the umbrella module:

.. code-block:: fortran

   USE MODE_ll                          ! halo exchanges, domain information, reductions, nesting...
   USE MODD_ARGSLIST_ll, ONLY: LIST_ll  ! type of the lists of fields to exchange

A few modules are not re-exported by ``MODE_ll`` and must be used explicitly when needed:
``MODE_REPRO_SUM`` (reproducible sums ``SUM_DD_*``, file :file:`mode_double_double.f90`),
``MODE_SUM2_ll`` (``GMAXLOC_ll``, ``GMINLOC_ll``), ``MODE_SPLITTINGZ_ll`` and ``MODE_TOOLSZ_ll``
(Z-splitting of the pressure solver).

**Naming convention:** a variable is *local* when it refers to the sub-domain of the current process
(its value differs from one process to another), and *global* when it refers to the whole domain (same
value on all processes). Global variables and the routines of the parallel library are suffixed by
``_ll``. For instance ``NIMAX_ll`` is the number of physical points along x of the whole domain, while
``IIMAX`` (from ``GET_DIM_PHYS_ll``) is the number of physical points of the local sub-domain.

**Useful variables:**

* ``IP`` (module ``MODD_VAR_ll``): number of the current process, **starting at 1** (MPI rank + 1)
* ``NPROC`` (module ``MODD_VAR_ll``): total number of processes
* ``NMNH_COMM_WORLD`` (module ``MODD_VAR_ll``): the Meso-NH MPI communicator, to be used instead of ``MPI_COMM_WORLD`` if a direct MPI call is unavoidable
* ``GSMONOPROC`` (module ``MODD_IO``): ``.TRUE.`` if the run uses a single process

Domain decomposition
*****************************************************************************

Physical domain, extended domain and halo
-----------------------------------------------------------------------------

To handle the lateral boundary conditions, model arrays are over-dimensioned by ``JPHEXT`` points on each
side of the global domain (outer points). ``JPHEXT`` is set in namelist ``NAM_CONF`` (default 1).
Vertically, there are ``JPVEXT=1`` outer points at the bottom and at the top.

* The **physical domain** is the inner area where the prognostic equations are solved: ``NIMAX_ll`` x ``NJMAX_ll`` points.
* The **extended domain** is the physical domain plus the outer points: ``(NIMAX_ll+2*JPHEXT)`` x ``(NJMAX_ll+2*JPHEXT)`` points.

The physical domain is split into non-overlapping **physical sub-domains**, one per process. Because
finite-difference stencils need values from the neighbouring sub-domains, each local array is allocated on
an **extended sub-domain**: the physical sub-domain plus

* a **halo** of width ``NHALO`` on the sides shared with another sub-domain,
* the ``JPHEXT`` outer points on the sides located on the border of the global domain.

The halo values are computed by the neighbouring processes and copied through MPI communications (halo
exchange). ``NHALO`` is set in namelist ``NAM_CONF`` (default 1); some options need a wider halo (e.g.
WENO schemes of the fire model BLAZE need ``NHALO>=2`` or ``3``). Note that a sub-domain must contain at
least ``NHALO`` physical points in each direction.

.. code-block:: text

   Global extended domain, 4 processes (2 x 2), JPHEXT = NHALO = 1

    +---+-------------------+-------------------+---+
    | o   o   o   o   o   o | o   o   o   o   o   o |    o : outer points (JPHEXT)
    +---+---------------+---+---+---------------+---+    h : halo points (NHALO),
    | o |   process 3   | h | h |   process 4   | o |        copies of the values
    | o |  (physical    | h | h |  (physical    | o |        of the neighbour
    | o |   sub-domain) | h | h |   sub-domain) | o |
    +---+---------------+---+---+---------------+---+
    | o | h   h   h   h | h | h | h   h   h   h | o |
    | o | h   h   h   h | h | h | h   h   h   h | o |
    +---+---------------+---+---+---------------+---+
    | o |   process 1   | h | h |   process 2   | o |
    | o |               | h | h |               | o |
    +---+---------------+---+---+---------------+---+
    | o   o   o   o   o   o | o   o   o   o   o   o |
    +---+-------------------+-------------------+---+

   Extended sub-domain of process 1 = its physical sub-domain
   + outer points (west, south) + halo (east, north)

Splitting strategy
-----------------------------------------------------------------------------

The splitting is computed automatically at initialization from the number of processes and the domain size.
It is controlled by ``CSPLIT`` in namelist ``NAM_CONF``:

* ``'BSPLITTING'`` (default): 2D splitting in boxes. ``NPROC`` is factorized as ``P1 x P2`` with
  ``P1`` the largest divisor lower than or equal to ``SQRT(NPROC)``; the larger factor is given to the larger
  horizontal dimension. Avoid prime numbers of processes, which lead to 1D splitting.
* ``'XSPLITTING'``: the domain is split along x only (each process holds the whole y extent).
* ``'YSPLITTING'``: the domain is split along y only.

When the numbers of points are not multiple of the numbers of sub-domains, the first sub-domains get one more point.
The Z-parallel pressure solver ``CPRESOPT='ZRESI'`` requires ``CSPLIT='BSPLITTING'``.

Index conventions and domain information
-----------------------------------------------------------------------------

Local arrays are always dimensioned on the extended sub-domain and use **local indices**, starting at 1
at the west/south edge of the extended sub-domain. Never use ``SIZE`` of a local array to deduce
global information: use the following routines (module ``MODE_TOOLS_ll``, available through ``MODE_ll``).

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Routine
     - Description
   * - ``GET_DIM_EXT_ll('B', IIU, IJU)``
     - Dimensions of the extended sub-domain (to allocate local arrays).
   * - ``GET_DIM_PHYS_ll('B', IIMAX, IJMAX)``
     - Dimensions of the physical sub-domain.
   * - ``GET_INDICE_ll(IIB, IJB, IIE, IJE)``
     - Local indices of the first and last physical points of the sub-domain. **Beware of the argument order** (x begin, y begin, x end, y end).
   * - ``GET_GLOBALDIMS_ll(IIMAX_ll, IJMAX_ll [,KMODEL])``
     - Dimensions of the global physical domain (without outer points).
   * - ``GET_OR_ll('B', IXOR, IYOR)``
     - Origin of the extended sub-domain in global indices (global indices include the outer points). A local index ``JI`` corresponds to the global index ``JI + IXOR - 1``.
   * - ``GET_INTERSECTION_ll(KXOR, KYOR, KXEND, KYEND, KXORI, KYORI, KXENDI, KYENDI, HDOM, KINFO [,KIP])``
     - Local indices ``(KXORI:KXENDI, KYORI:KYENDI)`` of the intersection between a region given in global indices ``(KXOR:KXEND, KYOR:KYEND)`` and the sub-domain. ``HDOM='PHYS'`` or ``'EXTE'`` selects the physical or extended sub-domain. ``KINFO=1`` if the intersection is empty. Used for budget boxes, relaxation areas, stations...
   * - ``LWEST_ll()``, ``LEAST_ll()``, ``LSOUTH_ll()``, ``LNORTH_ll()``
     - Logical functions: ``.TRUE.`` if the sub-domain of the current process touches the west/east/south/north border of the global domain.

In most routines, the computations are done on the physical sub-domain:

.. code-block:: fortran

   CALL GET_INDICE_ll(IIB, IJB, IIE, IJE)
   IKB = 1 + JPVEXT
   IKE = SIZE(PTHT,3) - JPVEXT
   !
   DO JK = IKB, IKE
     DO JJ = IJB, IJE
       DO JI = IIB, IIE
         ZWORK(JI,JJ,JK) = ...
       END DO
     END DO
   END DO

The values on the halo points are then either not needed, or obtained with a halo exchange.

Halo exchanges
*****************************************************************************

When is a halo exchange needed?
-----------------------------------------------------------------------------

A halo exchange is required each time a field is computed on the physical sub-domain only and is then used
with a horizontal stencil (finite differences, Shuman operators ``MXM``, ``DXF``, ``MYF``..., interpolations,
smoothing...) that reads values at ``JI±1`` or ``JJ±1`` on the border of the sub-domain.
Conversely, purely column-wise computations (most of the physics) do not need any exchange.

A missing halo update is the most common parallel bug: the results depend on the number of processes
or on the splitting, while a single-process run looks correct. Halo exchanges are costly: only exchange
the fields that really need it, and group fields in a single list to reduce the number of messages.

Lists of fields and UPDATE_HALO_ll
-----------------------------------------------------------------------------

The fields to exchange are gathered in a linked list of type ``LIST_ll``, which only stores pointers to the
fields (no copy). The list is then exchanged in a single call:

.. code-block:: fortran

   USE MODE_ll
   USE MODD_ARGSLIST_ll, ONLY: LIST_ll
   !
   TYPE(LIST_ll), POINTER :: TZFIELDS_ll => NULL()  ! list of fields to exchange
   INTEGER                :: IINFO_ll                ! return code of // routines
   !
   CALL ADD3DFIELD_ll( TZFIELDS_ll, ZUT, 'MY_ROUTINE::ZUT' )
   CALL ADD3DFIELD_ll( TZFIELDS_ll, ZVT, 'MY_ROUTINE::ZVT' )
   CALL ADD2DFIELD_ll( TZFIELDS_ll, ZZS, 'MY_ROUTINE::ZZS' )
   CALL UPDATE_HALO_ll( TZFIELDS_ll, IINFO_ll )
   CALL CLEANLIST_ll( TZFIELDS_ll )

* ``ADD2DFIELD_ll``, ``ADD3DFIELD_ll`` and ``ADD4DFIELD_ll`` (4D arrays are split in 3D slices) add a field
  to the list. The field must be a local array dimensioned on the extended sub-domain. The last argument is a
  name used in debug messages: use ``'ROUTINE::VARIABLE'``.
* ``UPDATE_HALO_ll(TPLIST, KINFO)`` updates the halo of all the fields of the list with the values of the
  neighbouring sub-domains. 2D and 3D fields can be mixed in the same list.
* ``CLEANLIST_ll(TPLIST)`` deallocates the list (not the fields). Always clean a local list before leaving
  the routine; the pointer must be disassociated (``=> NULL()`` or ``NULLIFY``) before the first ``ADD``.

A list can also be built once and exchanged several times (e.g. the list of prognostic variables
``TFIELDS_ll`` built in :file:`modeln.f90` and exchanged at each time step in :file:`exchange.f90`).

For a single 3D field, the wrapper ``GET_HALO`` (module ``MODI_GET_HALO``, file :file:`get_halo.f90`)
does the three steps in one call:

.. code-block:: fortran

   USE MODI_GET_HALO
   CALL GET_HALO( ZFIELD, HNAME='ZFIELD' )

1D fields along x or y (e.g. ``XXHAT``, ``XYHAT``) use the specific routines ``ADD1DFIELD_ll(HDIR, TPLIST, PFIELD, HNAME)``
with ``HDIR='X'`` or ``'Y'``, ``UPDATE_1DHALO_ll`` and ``CLEANLIST1D_ll`` with a list of type ``LIST1D_ll``.

Second layer of the halo (4th order schemes)
-----------------------------------------------------------------------------

With ``NHALO=1``, 4th order schemes (centred 4th order advection, 4th order numerical diffusion) need values
two points away from the border. This second layer is not stored in the arrays but in separate buffers
of type ``HALO2_ll`` (``WEST``, ``EAST``, ``SOUTH``, ``NORTH``), filled by ``UPDATE_HALO2_ll``:

.. code-block:: fortran

   USE MODD_ARGSLIST_ll, ONLY: LIST_ll, HALO2LIST_ll
   TYPE(LIST_ll),      POINTER :: TZFIELDS_ll => NULL()
   TYPE(HALO2LIST_ll), POINTER :: TZHALO2_ll  => NULL()
   !
   CALL INIT_HALO2_ll( TZHALO2_ll, 1, IIU, IJU, IKU, 'MY_ROUTINE::ZU' )  ! 1 = number of fields
   CALL ADD3DFIELD_ll( TZFIELDS_ll, ZU, 'MY_ROUTINE::ZU' )
   CALL UPDATE_HALO_ll( TZFIELDS_ll, IINFO_ll )                           ! first layer first
   CALL UPDATE_HALO2_ll( TZFIELDS_ll, TZHALO2_ll, IINFO_ll )              ! then second layer
   ...                                         ! use TZHALO2_ll%HALO2%WEST, %EAST...
   CALL CLEANLIST_ll( TZFIELDS_ll )
   CALL DEL_HALO2_ll( TZHALO2_ll )

The wrapper ``GET_HALO2(PSRC, TP_PSRC_HALO2_ll, HNAME)`` does the same for a single field.
``UPDATE_HALO2_ll`` must always be called after an ``UPDATE_HALO_ll`` of the same fields.

Physical boundaries
*****************************************************************************

Lateral boundary conditions (``CLBCX``, ``CLBCY`` = ``'CYCL'``, ``'OPEN'``, ``'WALL'``) are applied only by the
processes whose sub-domain touches the corresponding border. The code must therefore test the position of the
sub-domain with ``LWEST_ll()``, ``LEAST_ll()``, ``LSOUTH_ll()``, ``LNORTH_ll()`` instead of assuming that
index ``1`` or ``IIU`` is a domain border:

.. code-block:: fortran

   CALL GET_INDICE_ll(IIB, IJB, IIE, IJE)
   !
   IF ( LWEST_ll() .AND. HLBCX(1) == 'OPEN' ) THEN
     PUT(IIB-1,:,:) = ...        ! only processes on the west border
   END IF
   IF ( LEAST_ll() .AND. HLBCX(2) == 'OPEN' ) THEN
     PUT(IIE+1,:,:) = ...        ! only processes on the east border
   END IF

* Inside the domain, the halo points are filled by ``UPDATE_HALO_ll``; on the global borders, the outer
  points are filled by the lateral boundary conditions.
* With cyclic conditions (``'CYCL'``), the outer points are filled by ``UPDATE_HALO_ll`` like an internal halo:
  the domain is periodic for the communication library.
* A sub-domain can touch two opposite borders (e.g. ``LWEST_ll() .AND. LEAST_ll()`` with ``'YSPLITTING'``
  or a single process).

Global operations
*****************************************************************************

Any operation over the whole domain (sum, mean, min, max, search of a location, comparison to a threshold...)
must combine the local results of all the processes. **All processes must call these routines**, otherwise
the run is blocked (deadlock).

Reproducible sums
-----------------------------------------------------------------------------

A floating-point sum depends on the order of the additions: a naive global sum (local sums followed by
``MPI_ALLREDUCE``) gives results that depend on the number of processes. Meso-NH provides reproducible sums
based on double-double arithmetic (compensated summation), in module ``MODE_REPRO_SUM``:

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Routine
     - Description
   * - ``SUM_DD_R2_ll(PA(:,:))``
     - Scalar: global sum of a 2D horizontal array. The array must only contain the physical points of the sub-domain (``PA(IIB:IIE,IJB:IJE)``).
   * - ``SUM_DD_R2_R1_ll(PA(:,:))``
     - 1D array: global sums of a 2D array along its first dimension, one value per element of the second dimension.
   * - ``SUM_DD_R1_ll(PA(:))``
     - Scalar: global sum of a 1D array.

Example: horizontal mean of a 3D field (from :file:`tridz.f90`):

.. code-block:: fortran

   USE MODE_ll,        ONLY: GET_INDICE_ll, GET_GLOBALDIMS_ll
   USE MODE_REPRO_SUM, ONLY: SUM_DD_R2_ll
   !
   CALL GET_INDICE_ll(IIB, IJB, IIE, IJE)
   CALL GET_GLOBALDIMS_ll(IIMAX_ll, IJMAX_ll)
   ZINVMEAN = 1. / REAL(IIMAX_ll*IJMAX_ll)
   DO JK = 1, IKU
     ZMEAN(JK) = SUM_DD_R2_ll( PRHODJ(IIB:IIE,IJB:IJE,JK) ) * ZINVMEAN
   END DO

The function ``SUM3D_ll(PFIELD, KINFO [,KXOR,KYOR,KZOR,KXEND,KYEND,KZEND])`` also gives a reproducible sum
of a 3D field over the whole physical domain, or over a box given in global indices (the 6 bounds must be given
together). The vertical sum is done column by column on each process, then the horizontal sum uses
``SUM_DD_R2_ll``.

Other reductions
-----------------------------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 45 55

   * - Routine
     - Description
   * - ``MAX_ll(PFIELD, KINFO [,KXOR,...,KZEND])``, ``MIN_ll(...)``
     - Global maximum/minimum of a 3D field on the physical domain (or a box in global indices). Reproducible by nature.
   * - ``GMAXLOC_ll``, ``GMINLOC_ll`` (module ``MODE_SUM2_ll``)
     - Global indices of the maximum/minimum of a 1D, 2D or 3D field.
   * - ``REDUCESUM_ll(PRES, KINFO)``
     - In-place global sum of local values (scalar, 1D, 2D, 3D, real or integer): ``PRES`` contains the local value on input and the global sum on output. **Not reproducible** for real numbers: prefer the ``SUM_DD_*`` routines. Fine for integers (e.g. counting points).
   * - ``SUM_DIM1_DD_ll(PFIELD, PRES, KDIM, KINFO)``
     - Reproducible sum along one horizontal direction.
   * - ``GATHERALL_FIELD_ll(HDIR, PSEND, PRECV, KRESP)``
     - Gathers a distributed field into a global array (dimensioned on the global extended domain) available on all processes. ``HDIR='XY'`` for horizontal fields, ``'XX'`` or ``'YY'`` for 1D fields along x or y. Memory and communication expensive: use it only at initialization or for small 2D fields.

.. warning::

   Arrays covering the global domain should be avoided: their size does not decrease with the number of
   processes and they limit the size of the simulations. Use them only when an algorithm really needs it.

Grid-nesting
*****************************************************************************

Each model (``KMI = 1`` to ``NMODEL``) is split independently over **all** the processes: the sub-domain of
a child model generally does not match the sub-domain of its parent on the same process. The communications between
parent and child models are managed by the library:

* ``GO_TOMODEL_ll(KMODEL, KINFO)`` switches the current model of the parallel library: all the routines
  (``GET_INDICE_ll``, ``LWEST_ll``, ``UPDATE_HALO_ll``...) then refer to the splitting of model ``KMODEL``.
  It is independent of the Meso-NH routine ``GOTO_MODEL`` which switches the ``$n`` module variables: both
  must be consistent.
* ``GET_CHILD_DIM_ll(KCHILD, KX, KY, KINFO)``, called on the parent model, gives the dimensions of the
  local arrays receiving the parent fields on the child sub-domain.

**One-way nesting (parent to child)**, e.g. :file:`ini_one_wayn.f90`, :file:`one_wayn.f90`: the parent fields are sent
to arrays covering the child sub-domain at the parent resolution, then interpolated by the child.

.. code-block:: fortran

   CALL GO_TOMODEL_ll(KDAD, IINFO_ll)                    ! go to the parent model
   CALL GET_CHILD_DIM_ll(KMI, IDIMX, IDIMY, IINFO_ll)    ! dimensions of the receiving arrays
   ALLOCATE(ZTUM(IDIMX,IDIMY,IKU))
   !
   CALL SET_LSFIELD_1WAY_ll(XUT,  ZTUM,  KMI)            ! parent field -> receiving array
   CALL SET_LSFIELD_1WAY_ll(XTHT, ZTTHM, KMI)
   CALL LS_FORCING_ll(KMI, IINFO_ll)                     ! communications
   !
   CALL GO_TOMODEL_ll(KMI, IINFO_ll)                     ! back to the child model
   CALL UNSET_LSFIELD_1WAY_ll()
   ! ... interpolation of ZTUM, ZTTHM on the child grid

**Two-way nesting (child to parent feedback)**, e.g. :file:`two_wayn.f90`: the child fields averaged at the
parent resolution are sent back to the parent sub-domains. ``GET_FEEDBACK_COORD_ll`` gives the coordinates
of the feedback area, ``SET_LSFIELD_2WAY_ll(PFIELD, PTFIELD)`` declares the fields, ``LS_FEEDBACK_ll(KINFO)``
does the communications and ``UNSET_LSFIELD_2WAY_ll(KMODEL)`` cleans the lists.

.. _parallel_pressure_solver:

Pressure solver and Z-splitting
*****************************************************************************

The pressure solver uses a direct solver of the flat Laplacian operator (``FLAT_INV``), either as the exact
solver (flat cartesian cases) or as a preconditioner of the iterative solvers. It relies on FFTs along x and y,
which need whole lines of the domain on a single process. The data are thus **transposed** between several
distributions:

* ``FLAT_INV`` (:file:`pressure_solver/flat_inv.f90`): 2D sub-domains ``B`` → x-slices → y-slices and back, with
  ``REMAP_2WAY_X_ll``, ``REMAP_X_Y_ll``, ``REMAP_Y_X_ll`` and ``REMAP_X_2WAY_ll``. The dimensions of the
  slices are given by ``GET_DIM_EXT_ll('X',...)`` and ``GET_DIM_EXT_ll('Y',...)``. With this solver,
  the number of processes is limited by the number of points along x or y.
* ``FLAT_INVZ`` (:file:`pressure_solver/flat_invz.f90`), used with ``CPRESOPT='ZRESI'``: the vertical
  dimension is also split during the transpositions, through 4 distributions (``SXP1_YP2_Z``,
  ``SX_YP2_ZP1``, ``SXP2_Y_ZP1``, ``SXP2_YP1_Z``) and the ``REMAP_<from>_<to>_ll`` routines of
  ``MODE_SPLITTINGZ_ll``. With ``NPROC = P1 x P2``, x (or y) lines are distributed over ``P2`` processes and
  levels over ``P1`` processes, which allows using many more processes. It requires ``CSPLIT='BSPLITTING'``.

These distributions are only used inside the solvers: other routines always work on the 2D splitting ``B``.

The Z-splitting is tuned by namelist ``NAM_CONFZ`` (expert parameters, read by all the programs):

.. list-table::
   :header-rows: 1
   :widths: 30 15 55

   * - Variable
     - Default
     - Description
   * - ``NZ_PROC``
     - 0
     - Number of processes ``P1`` along z for the Z-splitting. 0 = automatic. It also sets the number of sub-domains along x of the 2D splitting.
   * - ``MPI_BUFFER_SIZE``
     - 40
     - Size (in MB) of the buffer attached for ``MPI_BSEND`` communications. Increase it in case of MPI buffer errors on large domains.
   * - ``LMNH_MPI_BSEND``
     - ``.TRUE.``
     - Use buffered ``MPI_BSEND`` for halo exchanges, otherwise non-blocking ``MPI_ISEND``.
   * - ``LMNH_MPI_ALLTOALLV_REMAP``
     - ``.FALSE.``
     - Use ``MPI_ALLTOALLV`` for the Z-splitting transpositions instead of point-to-point communications.
   * - ``NZ_VERB``
     - 0
     - Verbosity of the Z-splitting (>= 5 prints the splitting information).

Initialization of the parallel library
*****************************************************************************

This part is only useful to maintainers of the initialization of the programs. The parallel library must be
initialized before any other call to it:

#. ``IO_Init`` (called at the start of every program) initializes MPI and ``NMNH_COMM_WORLD``.
#. ``INI_SIZE_n`` (:file:`ini_sizen.f90`) gives the configuration of each model to the library:
   ``SET_SPLITTING_ll(CSPLIT)``, ``SET_JP_ll(JPMODELMAX, JPHEXT, JPVEXT, NHALO)``, ``SET_DIM_ll(NIMAX_ll, NJMAX_ll, NKMAX)``,
   then for each model ``SET_LBX_ll``, ``SET_LBY_ll``, ``SET_XRATIO_ll``, ``SET_YRATIO_ll``,
   ``SET_XOR_ll``, ``SET_XEND_ll``, ``SET_YOR_ll``, ``SET_YEND_ll``, ``SET_DAD_ll``.
#. ``INI_PARAZ_ll(KINFO)`` computes the splittings of all the models (2D, transpositions, Z-splitting) and the
   communication patterns (halos, nesting).
#. ``END_PARA_ll(KINFO)`` (in :file:`finalize_mnh.f90`) finalizes MPI at the end of the program.

Rules for developers
*****************************************************************************

* Use the routines of the parallel library rather than direct MPI calls. If a direct call is unavoidable, use
  the communicator ``NMNH_COMM_WORLD`` and the MPI types ``MNHREAL_MPI``, ``MNHINT_MPI`` (module
  ``MODD_PRECISION``), which follow the real and integer precision chosen at compilation.
* Allocate local arrays on the extended sub-domain (``IIU``, ``IJU``) and loop on the physical sub-domain
  (``IIB:IIE``, ``IJB:IJE``).
* After computing a field on the physical sub-domain, update its halo before using it in a horizontal stencil.
* Apply lateral boundary conditions only under ``LWEST_ll()``, ``LEAST_ll()``, ``LSOUTH_ll()``, ``LNORTH_ll()``.
* Use reproducible global operations (``SUM_DD_*``, ``SUM3D_ll``, ``MAX_ll``, ``MIN_ll``): never compute
  a global quantity from the local arrays only.
* Collective routines (halo exchanges, global reductions, gathers, and also all the I/O routines
  ``IO_Field_read``, ``IO_Field_write``, ``IO_File_open``, ``IO_File_close``) must be called by **all** the
  processes, in the same order. Never call them inside a test depending on the process
  (``IF (IP==1)``, ``IF (LWEST_ll())``, test on a local value...), otherwise the run is blocked.
* Write messages with ``Print_msg`` (only process 1 writes by default) or in the output listing file. A
  ``Print_msg`` with level ``NVERB_FATAL`` called by any process stops all the processes.
* Avoid global arrays (dimensioned on the whole domain).
* **Test your development on several numbers of processes** (e.g. 1, 2 and 4 processes and a prime number
  of processes) and compare the results: they must be identical (bit-for-bit). Different results usually reveal a
  missing halo update, a boundary condition applied by the wrong process, or a non-reproducible global sum.
