IBM: Mock Urban Setting Test (IBM-MUST)
========================================

Case description
----------------
The Immersed Boundary Method (IBM) of Meso-NH represents obstacles (buildings, walls, objects) inside a flat Cartesian grid:
the obstacles are described by a level-set function computed by PREP_IDEAL_CASE or PREP_REAL_CASE (``NAM_IBM_LSF``) and the
boundary conditions at their surfaces are imposed through ghost-cell forcing (``NAM_IBM_PARAMn``). It allows LES of the flow
around sharp obstacles at metric or sub-metric resolution without a terrain-following coordinate.

The IBM-MUST case reproduces the Mock Urban Setting Test (MUST) field experiment carried out in 2001 at the US Army Dugway Proving
Ground (Utah): an array of 120 shipping containers (12.2 m x 2.42 m x 2.54 m) arranged in 10 rows of 12, used to study the flow
and the dispersion of a tracer in an idealized urban environment (Yee and Biltoft, 2004). It is the reference validation of
the IBM against observations.

The case uses two nested domains: a 0.6 m father domain without obstacles produces a turbulent boundary layer, and a 0.3 m son
domain contains the containers (IBM), with a turbulent inflow obtained by the recycling method (``LRECYCL=T``).

.. warning::

   The IBM cases need a ``make user`` compilation (``VER_USER=IBM``) with the routines provided in ``hpc/IBM/SOURCES``
   (``mode_sbl_depth.f90``, ``mode_tke_eps_sources.f90``); the script ``integration_cases/tools/set_profile_user.sh`` creates
   the corresponding profile.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/IBM/MUST

        - :dir:`folder` 001_prep_ideal_case : father domain (``run_prep_ideal_case``) ; containers in ibm_idea.nam
        - :dir:`folder` 002_mesonh : spin-up of the father domain (``run_mesonh``)
        - :dir:`folder` 003_spawn_D2 : SPAWNING of the son domain (``run_spawning``)
        - :dir:`folder` 004_prep_real_D2_IBM : PREP_REAL_CASE of the son domain with the obstacles (``run_prep``)
        - :dir:`folder` 005_MNHD2 : two-domain run (``run_mesonh``, segments ``run_mesonh1`` to ``run_mesonh3``)
        - :dir:`folder` 006_python : plots (``run_python``)

   As explained in ``005_MNHD2/readme``, the routine non-regression test is a single segment; the comparison with the
   observations requires the full run (three segments, 410 s in total).

Configuration
----------------
.. csv-table::
   :header: Parameter, Father domain (D1), Son domain (D2)
   :widths: 30, 30, 30

   Horizontal grid, 1200 x 1200 (0.6 m: 720 m x 720 m), 600 x 600 (0.3 m ; ratio 2)
   Vertical grid, 40 levels: 0.3 m up to 6 m then stretched (14.5 %), same
   Obstacles, none, 120 containers (parallelepipeds) - IBM
   Time step, 0.02 s, 0.02 s
   Integration length, 40 s spin-up then 150 s (two-domain run), -
   Lateral boundary conditions, open, open with turbulence recycling
   Advection, WENO5 + RK53 / PPM_01, WENO5 + RK53 / PPM_01 ; ``CIBM_ADV='LOWORD'``
   Turbulence, TKEL 3D (DEAR), TKEL 3D (DEAR)
   Cloud scheme / Convection / Radiation, NONE, NONE

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_prep_ideal_case, run_prep_ideal_case
   002_mesonh, run_mesonh
   003_spawn_D2, run_spawning
   004_prep_real_D2_IBM, run_prep
   005_MNHD2, run_mesonh (or run_mesonh1 / run_mesonh2 / run_mesonh3 for the full run)
   006_python, run_python

Specificities
----------------
**Scientific specificities**

- Flow through a regular array of obstacles: channelling, wakes, wind direction changes in the array
- Comparison with the MUST measurements (wind speed and direction profiles, TKE)

**Technical specificities**

- Obstacles introduced at the PREP_REAL_CASE step of the son domain (``LIBM_LSF=T`` in PRE_REAL1.nam)
- Turbulence recycling at the inflow of the son domain
- Restart in segments (130 s each)

Validation
----------------
The figures (``plot_IBM_MUST_full.py``) show horizontal cross-sections of the flow in the array and vertical profiles of wind
speed, wind direction and TKE at the measurement towers, compared with the MUST observations (only meaningful for the full
410 s run), and wind spectra.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos, 128 cores per node).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   IBM/MUST, 001_prep_ideal_case, 4 nodes / 256 cores, 2 h
   IBM/MUST, 002_mesonh, 15 nodes / 1600 cores, 3 h
   IBM/MUST, 004_prep_real_D2_IBM, 1 node / 40 cores, 1 h
   IBM/MUST, 005_MNHD2 (per segment), 15 nodes / 1600 cores, 20 h to 23 h

References
----------------
- Auguste, F., G. Réa, R. Paoli, C. Lac, V. Masson, and D. Cariolle, 2019: Implementation of an immersed boundary method in the Meso-NH v5.2 model: applications to an idealized urban environment. Geoscientific Model Development, 12, 2607-2633.
- Auguste, F., C. Lac, V. Masson, and D. Cariolle, 2020: Large-eddy simulations with an immersed boundary method: Pollutant dispersion over urban terrain. Atmosphere, 11, 113.
- Yee, E., and C. A. Biltoft, 2004: Concentration fluctuation measurements in a plume dispersing through a regular array of obstacles. Boundary-Layer Meteorology, 111, 363-415.
