Tropical squall line (COPT81)
==============================

Case description
----------------
The COPT81 case is a two-dimensional simulation of the tropical squall line observed on 22-23 June 1981 in northern Ivory Coast
(West Africa) during the COPT 81 experiment (Convection Profonde Tropicale 1981). The model is initialized at 00 UTC on 23 June
from the pre-squall sounding, and the convection is triggered by a thermal perturbation; the simulation is run in a frame moving
with the squall line (``LTRANS=T``) so that the system stays in the domain during the 8 hours of simulation.

This squall line is one of the historical reference cases of Meso-NH (e.g. :cite:t:`caniaux_numerical_1994`; Redelsperger and
Lafore, 1988): it has a well-defined convective region, trailing stratiform region and rear inflow. It is used to evaluate the
mixed-phase microphysics schemes (ICE3 and LIMA) and the **budget diagnostics** (``NAM_BUDGET``) in their two forms: budgets
over a box (``CBUTYPE='CART'``) and budgets over masked regions (``CBUTYPE='MASK'``, e.g. convective / stratiform parts).

.. warning::

   This case needs a ``make user`` compilation (``VER_USER=COPT81``) with the routines provided in ``COPT81/SOURCES``
   (``initial_guess.f90``, ``read_exsegn.f90``, ``set_rsou.f90`` for the initialization, ``set_mask.f90`` for the budget masks).

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/COPT81

        - :dir:`folder` COPT81_CART, COPT81_CART_LIMA, COPT81_MASK, COPT81_MASK_LRED : one directory per variant, each with 001_prep_ideal, 002_mesonh, 003_python (and 004_diag for COPT81_CART_LIMA)
        - :dir:`folder` SOURCES : user routines to compile with ``make user``

   The different steps must be performed in the order indicated by the directory numbers (``make`` in each variant).

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Idealized (applicative) case
   Dynamics, 2D non-hydrostatic
   Horizontal grid, 320 x 1 points (1250 m: 400 km)
   Vertical grid, 46 levels (manual grid): 72 m at the ground to 700 m (top at 22 km)
   Initial state, COPT81 sounding of 23 June 1981 00 UTC (``CIDEAL='RSOU'``) + thermal perturbation
   Integration length, 28800 s (8 h)
   Time step, 10 s (CART variants) / 5 s (MASK variants)
   Advection, CEN4TH + RKC4 (momentum) / PPM_01 (meteorological variables)
   Lateral boundary conditions, open in x / cyclic in y ; moving frame (``LTRANS=T``)
   Turbulence, TKEL 3D (DELT mixing length)
   Cloud scheme, ICE3 or LIMA
   Deep convection / Shallow convection / Radiation, NONE
   Surface, sea with prescribed fluxes (``CSEA='FLUX'``)

Declination
-------------
.. csv-table::
   :header: Configuration, Cloud scheme, Budgets, Description
   :widths: 25, 15, 20, 40

   COPT81_CART, ICE3, CART, "budgets of u, w, θ and of all hydrometeors over the whole domain"
   COPT81_CART_LIMA, LIMA, CART, same with LIMA (activation and nucleation of aerosols) ; a DIAG step computes additional fields
   COPT81_MASK, ICE3 (``LRED=F``), MASK, budgets of all the processes over 2 masked zones (``CBULIST_xx='ALL'``)
   COPT81_MASK_LRED, ICE3 (``LRED=T``), MASK, same with the reorganized ICE3 code (``LRED=T``)

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_prep_ideal, run_prep_ideal_case_xyz
   002_mesonh, run_mesonh_xyz
   004_diag (COPT81_CART_LIMA only), run_diag
   003_python, run_python

Specificities
----------------
**Scientific specificities**

- 2D tropical squall line with convective and stratiform regions
- Mixed-phase microphysics: ICE3 (one-moment) or LIMA (two-moment for liquid species and ice)
- Process budgets of the microphysics (autoconversion, accretion, riming, melting, sedimentation...)

**Technical specificities**

- Moving frame (``LTRANS=T``) to follow the squall line
- Budgets in CART and MASK modes (``NAM_BUDGET``) with hourly averages (``XBULEN=3600``)
- Comparison of the ``LRED=F`` and ``LRED=T`` versions of ICE3
- User routines for the initialization and the budget masks

Validation
----------------
The figures show the evolution of the squall line (cloud and precipitation fields) and the budgets of the microphysical processes
for each hydrometeor. They are used to check the consistency of the budget terms (the sum of the terms must equal the total
tendency) and to compare ICE3 (``LRED=F``/``T``) and LIMA.

Numerical resources
--------------------
1 core, a few minutes to a few tens of minutes per variant (local case, also run by the nightly CI).

References
----------------
- :cite:t:`caniaux_numerical_1994`
- :cite:t:`pinty_mixed-phase_1998` (ICE3)
- :cite:t:`vie_lima_2016` (LIMA)
- Redelsperger, J.-L., and J.-P. Lafore, 1988: A three-dimensional simulation of a tropical squall line: Convective organization and thermodynamic vertical transport. Journal of the Atmospheric Sciences, 45, 1334-1356.
- Chong, M., P. Amayenc, G. Scialom, and J. Testud, 1987: A tropical squall line observed during the COPT 81 experiment in West Africa. Part I: Kinematic structure inferred from dual-Doppler radar data. Monthly Weather Review, 115, 670-694.
