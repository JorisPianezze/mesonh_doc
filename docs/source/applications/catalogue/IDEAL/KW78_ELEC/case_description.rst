Idealized electrified storm (KW78_ELEC)
========================================

Case description
----------------
The KW78_ELEC case simulates an idealized isolated cumulonimbus in the environment of Klemp and Wilhelmson (1978), triggered by a
warm bubble (+1.5 K), with the electrical scheme of Meso-NH activated. KW78 is the historical Meso-NH test case for deep
convection (also available without electricity in ``examples/test_cases/003_KW78``).

Four one-hour simulations are performed to test the electrical scheme with the different microphysics schemes it can be coupled
with: the former version (ELE3, with ICE3 and ``LRED=F``) and the current version (ELE4) with ICE3 (``LRED=T``) and with LIMA
in a partial or total two-moment configuration. It is a short and cheap case to check charge separation, electric field and
flash triggering before running the longer STERAO case.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/KW78_ELECTRICITY

        - :dir:`folder` 001_prep_ideal_case : initial state (``run_prep``)
        - :dir:`folder` 002_mesonh : one directory per variant: old, ice3, lima, lima2 (``run_mesonh_xyz``)
        - :dir:`folder` 003_python : flash and charge plots (``run_python``)

   ``README`` describes the variants and the expected outputs.

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Idealized (applicative) case
   Dynamics, 3D anelastic (``CEQNSYS='LHE'``)
   Horizontal grid, 40 x 40 points (1 km: 40 km x 40 km)
   Vertical grid, 30 levels with constant 500 m spacing (top at 15 km)
   Initial state, Klemp and Wilhelmson (1978) sounding (``CIDEAL='RSOU'``) + thermal bubble of 1.5 K
   Integration length, 3600 s (1 h)
   Time step, 2.5 s
   Advection, WENO5 + RK53 (momentum) / PPM_01 (meteorological variables)
   Lateral boundary conditions, open
   Coriolis force, disabled
   Turbulence, NONE
   Cloud scheme, ICE3 or LIMA
   Electrical scheme, ELE3 or ELE4 (non-inductive charging of Takahashi)
   Deep convection / Shallow convection / Radiation, NONE

Declination
-------------
.. csv-table::
   :header: Configuration, CSEG, Cloud scheme, Electrical scheme
   :widths: 25, 15, 35, 25

   KW78_ELECTRICITY/002_mesonh/old, IC3E3, ICE3 (``LRED=F``), ELE3
   KW78_ELECTRICITY/002_mesonh/ice3, IC3E4, ICE3 (``LRED=T``), ELE4
   KW78_ELECTRICITY/002_mesonh/lima, LI1E4, LIMA 2 moments for c r i ; 1 moment for s g, ELE4
   KW78_ELECTRICITY/002_mesonh/lima2, LI2E4, LIMA 2 moments for c r i s g (no hail), ELE4

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_prep_ideal_case, run_prep
   002_mesonh/<variant>, run_mesonh_xyz
   003_python, run_python

Specificities
----------------
**Scientific specificities**

- Isolated deep convective cell in a sheared environment
- Non-inductive charging during collisions between ice particles and graupel (Takahashi)
- Electric field, lightning flash triggering and neutralization

**Technical specificities**

- Small domain (40 x 40 x 30 points) and short simulation (1 h): cheap test of the electrical scheme
- Same initial state for the four variants (ICE3/LIMA, ELE3/ELE4)

Validation
----------------
The figures (``plot_flash.py``, ``plot_CV_elec_MNH.py``) show, for each variant, the time series and locations of the flashes and
vertical cross-sections of the hydrometeors, charge densities and electric field every 10 minutes. The charge structure and the
number of flashes should be similar between ELE3 and ELE4 with ICE3, and physically consistent with LIMA.

Numerical resources
--------------------
Values of the SBATCH headers.

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   KW78_ELECTRICITY, 001_prep_ideal_case, 1 core, 10 min
   KW78_ELECTRICITY, ice3, 1 core, 1 h
   KW78_ELECTRICITY, old / lima / lima2, 1 node / 8 cores, 2 h

References
----------------
- :cite:t:`barthe_cells_2012`
- Klemp, J. B., and R. B. Wilhelmson, 1978: The simulation of three-dimensional convective storm dynamics. Journal of the Atmospheric Sciences, 35, 1070-1096.
