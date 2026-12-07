IBM: flow past a cylinder (IBM-CYLINDER)
=========================================

Case description
----------------
The Immersed Boundary Method (IBM) of Meso-NH represents obstacles (buildings, walls, objects) inside a flat Cartesian grid:
the obstacles are described by a level-set function computed by PREP_IDEAL_CASE or PREP_REAL_CASE (``NAM_IBM_LSF``) and the
boundary conditions at their surfaces are imposed through ghost-cell forcing (``NAM_IBM_PARAMn``). It allows LES of the flow
around sharp obstacles at metric or sub-metric resolution without a terrain-following coordinate.

The IBM-CYLINDER case simulates the quasi-2D flow past a vertical cylinder (radius 160 m) in a channel bounded by two walls
(``CLBCY='WALL'``), without turbulence scheme. Behind the cylinder, the flow develops a Kármán vortex street whose shedding
frequency (Strouhal number) is a classical validation of the representation of a curved obstacle by the IBM.

.. warning::

   The IBM cases need a ``make user`` compilation (``VER_USER=IBM``) with the routines provided in ``hpc/IBM/SOURCES``
   (``mode_sbl_depth.f90``, ``mode_tke_eps_sources.f90``); the script ``integration_cases/tools/set_profile_user.sh`` creates
   the corresponding profile.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/IBM/CYLINDER

        - :dir:`folder` 001_prep_ideal_case : PRE_IDEA1.nam and obstacle description ibm_idea.nam (``run_prep_ideal_case``)
        - :dir:`folder` 002_mesonh : run (``run_mesonh``)
        - :dir:`folder` 003_python : plots (``run_python``)

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Idealized (applicative) case
   Horizontal grid, 600 x 400 points (10 m: 6 km x 4 km)
   Vertical grid, 10 levels with constant 10 m spacing
   Obstacle, vertical cylinder (ellipsoid of infinite height) of radius 160 m
   Initial state, constant profiles (``CIDEAL='CSTN'``)
   Integration length, 100000 s
   Time step, 2.5 s
   Advection, WENO5 + RK53 (momentum) / PPM_01 ; ``CIBM_ADV='LOWORD'``
   Lateral boundary conditions, open in x / walls in y
   Turbulence / Cloud scheme / Convection / Radiation, NONE
   Surface, no surface scheme (``CSURF='NONE'``)

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_prep_ideal_case, run_prep_ideal_case
   002_mesonh, run_mesonh
   003_python, run_python

Specificities
----------------
**Scientific specificities**

- Laminar-like flow past a circular cylinder: Kármán vortex street

**Technical specificities**

- Curved obstacle (ellipsoid type in ``ibm_idea.nam``)
- Wall boundary conditions in y (``CLBCY='WALL'``) and no turbulence scheme
- Long integration (100 000 s) to sample many shedding periods

Validation
----------------
The figures (``plot_IBM_CYLINDER.py``) show the vortex street in horizontal cross-sections and the spectrum of the velocity
behind the cylinder (shedding frequency).

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos, 128 cores per node).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   IBM/CYLINDER, 001_prep_ideal_case, 1 node / 40 cores, 5 min
   IBM/CYLINDER, 002_mesonh, 5 nodes / 480 cores, 5 h

References
----------------
- Auguste, F., G. Réa, R. Paoli, C. Lac, V. Masson, and D. Cariolle, 2019: Implementation of an immersed boundary method in the Meso-NH v5.2 model: applications to an idealized urban environment. Geoscientific Model Development, 12, 2607-2633.
- Auguste, F., C. Lac, V. Masson, and D. Cariolle, 2020: Large-eddy simulations with an immersed boundary method: Pollutant dispersion over urban terrain. Atmosphere, 11, 113.
