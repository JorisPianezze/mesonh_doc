Moist convective boundary layer (IHOP)
============================================================

Case description
----------------

The International H2O Project (IHOP) case simulates the diurnal development of a dry-to-moist convective boundary layer over land
(Southern Great Plains, 14 June 2002), based on the IHOP_2002 field campaign :cite:p:`weckwerth_overview_2004`. It is the reference
Meso-NH case for a clear convective boundary layer growing into a free troposphere with strong moisture variability: it was used
to study water vapour variability and thermals in the CBL :cite:p:`couvreux_resolved_2010` and to build the thermal plume
parameterizations of the eddy-diffusivity mass-flux scheme :cite:p:`pergaud_parameterization_2009`.

The case exists in two configurations that are meant to be compared:

- a **3D Large Eddy Simulation** (50 m), the reference, in which the thermals are resolved;
- a **1D single column** in which turbulence and thermals are parameterized (1D TKE scheme + EDKF mass flux), run with two mixing
  lengths (BL89 and RM17).

.. warning::

   The 3D configuration requires MPI parallelization; the 1D configuration runs on a single core.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/IHOP

        - :dir:`folder` 1D : PRE_IDEA1.nam, EXSEG1.nam_BL89 and EXSEG1.nam_RM17 (``run_prep_ideal_case`` then ``run_mesonh``)
        - :dir:`folder` 3D : PRE_IDEA1.nam and EXSEG1.nam (``run_prep_ideal`` then ``run_mesonh``)
        - :dir:`folder` PYTHON : script to plot the figures (``run_python``)

   Each job submits the next one (``sbatch``): launching the first script runs the whole chain.

Numerical set-up
----------------

.. tab-set::

   .. tab-item:: Grids

      .. list-table::
         :header-rows: 1
         :widths: 40 30 30

         * - Parameter
           - 1D
           - 3D

         * - Domain
           - Cartesian flat domain
           - Cartesian flat domain

         * - Horizontal grid
           - 1 x 1 pt
           - 256 x 256 pt (12.8 km x 12.8 km)

         * - Horizontal resolution
           - 100 m (not used in 1D)
           - 50 m

         * - Vertical grid
           - 100 levels, constant 40 m (top at 4 km)
           - 90 levels (manual grid), 10 m near the ground to 246 m at the top (3.9 km)

   .. tab-item:: Dynamics

      .. list-table::
         :header-rows: 1
         :widths: 40 30 30

         * - Parameter
           - 1D
           - 3D

         * - Integration length
           - 25200 s (7 h)
           - 50400 s (14 h)

         * - Time step
           - 10 s
           - 1 s

         * - Advection (momentum / scalars)
           - CEN4TH / PPM_01
           - CEN4TH + RKC4 / PPM_01

         * - Lateral boundary condition
           - Cyclic
           - Cyclic

         * - Coriolis force
           - Disabled
           - Enabled

   .. tab-item:: Physics

      .. list-table::
         :header-rows: 1
         :widths: 40 30 30

         * - Scheme
           - 1D
           - 3D

         * - Turbulence
           - TKEL 1D, BL89 or RM17 mixing length
           - TKEL 3D, DEAR mixing length

         * - Cloud microphysics
           - REVE (saturation adjustment)
           - NONE

         * - Shallow convection
           - EDKF
           - NONE

         * - Deep convection
           - NONE
           - NONE

         * - Radiation
           - NONE
           - NONE

   .. tab-item:: Forcings

      .. list-table::
         :header-rows: 1
         :widths: 50 50

         * - Parameter
           - Value

         * - Surface
           - Prescribed time-varying surface fluxes (``NAM_IDEAL_FLUX``)

         * - Large-scale forcing
           - Geostrophic wind, large-scale advection tendencies of θ and r\ :sub:`v` and large-scale vertical motion (``NAM_FRC``)

   .. tab-item:: Diagnostics

      .. list-table::
         :header-rows: 1
         :widths: 50 50

         * - Parameter
           - Value

         * - LES diagnostics
           - ``LLES_MEAN`` (1D and 3D) ; conditional sampling ``LCONDSAMP`` (3D)

Specificities
----------------
**Scientific specificities**

- Clear (dry to weakly moist) convective boundary layer over land, with entrainment of dry free-tropospheric air
- Strong water vapour variability inside the CBL, sampled by a passive tracer emitted at the surface (conditional sampling)
- 1D/3D pair: the LES profiles are the reference for the parameterized (EDKF + 1D turbulence) column

**Technical specificities**

- 1D: two runs from the same initial file, differing only by the mixing length (``CTURBLEN='BL89'`` or ``'RM17'``)
- 3D: 256 x 256 x 90 points, 1 s time step, DEAR mixing length (LES mode)
- Surface fluxes forced with ``NAM_IDEAL_FLUX`` (no surface scheme)
- Conditional sampling (``NAM_CONDSAMP``) and LES budgets (``NAM_LES``)

Validation
----------------
The case validates the representation of the growth of the convective boundary layer and of the thermals by the turbulence
scheme. The figures (``plot_IHOP.py``) compare the 1D runs (BL89, RM17) with the LES (resolved + subgrid contributions):

- mean profiles of potential temperature and wind (MEAN_TH, MEAN_U, MEAN_V),
- vertical fluxes of heat and momentum (RES_WTH + SBG_WTHL, RES_WU/WV + SBG_WU/WV) and θ variance,
- TKE (resolved + subgrid) and eddy diffusivities (SBG_KM, SBG_KH).

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos, 128 cores per node).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   IHOP/1D, prep + run, 1 core, 5 min + 30 min
   IHOP/3D, prep_ideal, 1 node / 32 cores, 10 min
   IHOP/3D, mesonh, 20 nodes / 2560 cores, 3 h

References
----------------
- :cite:t:`weckwerth_overview_2004`
- :cite:t:`couvreux_resolved_2010`
- :cite:t:`pergaud_parameterization_2009`
- :cite:t:`rodier_evaluation_2017` (RM17 mixing length)
- Couvreux, F., F. Guichard, J.-L. Redelsperger, C. Kiemle, V. Masson, J.-P. Lafore and C. Flamant, 2005: Assessment of water vapour variability within a convective boundary layer over land using Large Eddy Simulations and IHOP observations. Quarterly Journal of the Royal Meteorological Society, 131(611), 2665-2693.
