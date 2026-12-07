Turbulence recycling in a nested domain (RECYCLING)
====================================================

Case description
----------------
When a fine LES domain with open boundaries is nested in a coarser domain, the flow entering the son domain is too smooth: the
resolved turbulence needs some distance (spin-up fetch) to develop. The **turbulence recycling method** of Meso-NH
(``LRECYCL=T``, ``NAM_RECYCL_PARAMn``) samples the turbulent fluctuations on a plane inside the son domain and re-injects them at
the inflow boundary, so that the inflow is turbulent from the start.

The RECYCLING case tests this method in a turbulent boundary layer without obstacles: a 96 m father domain with cyclic
boundaries is spun up for about 55 h, then a 24 m son domain is spawned and the two-domain simulation is run with and without
recycling. It is the technical basis of the MUST and CUBE IBM cases.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/RECYCLING

        - :dir:`folder` 001_prep_ideal_case : father domain (``run_prep_ideal_case``)
        - :dir:`folder` 002_mesonh : spin-up of the father domain (``run_mesonh``)
        - :dir:`folder` 003_spawn_D2 : SPAWNING of the son domain (``run_spawning``)
        - :dir:`folder` 004_prep_real_D2 : PREP_REAL_CASE of the son domain (``run_prep``)
        - :dir:`folder` 005_MNHD2 : two-domain run with recycling (``run_mesonh``)
        - :dir:`folder` 005_MNHD2_NORECY : two-domain run without recycling (``run_mesonh``)
        - :dir:`folder` 006_python : plots (``run_python``)

Configuration
----------------
.. csv-table::
   :header: Parameter, Father domain (D1), Son domain (D2)
   :widths: 30, 30, 30

   Horizontal grid, 200 x 200 (96 m: 19.2 km x 19.2 km), 320 x 320 (24 m ; ratio 4)
   Vertical grid, 125 levels: 0.3 m up to 6 m then stretched (9.5 %) to 50 m, same
   Initial state, sounding (``CIDEAL='RSOU'``) with large-scale forcing, spawned from D1
   Integration length, 199980 s (55.5 h) spin-up then 9999 s, 9999 s
   Time step, 1.5 s, 0.3 s (NDTRATIO = 5)
   Advection, CEN4TH + RKC4 / PPM_01, CEN4TH + RKC4 / PPM_01
   Lateral boundary conditions, cyclic, open (+ recycling in 005_MNHD2)
   Turbulence, TKEL 3D (HM21), TKEL 3D (HM21)
   Cloud scheme / Convection / Radiation, NONE, NONE

Declination
-------------
.. csv-table::
   :header: Configuration, Description
   :widths: 30, 50

   RECYCLING/005_MNHD2, two-domain run with turbulence recycling in D2 (``LRECYCL=T``)
   RECYCLING/005_MNHD2_NORECY, two-domain run without recycling (reference)

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_prep_ideal_case, run_prep_ideal_case
   002_mesonh, run_mesonh
   003_spawn_D2, run_spawning
   004_prep_real_D2, run_prep
   005_MNHD2 / 005_MNHD2_NORECY, run_mesonh
   006_python, run_python

Specificities
----------------
**Scientific specificities**

- Development of resolved turbulence at the inflow of a nested LES domain

**Technical specificities**

- Recycling parameters in ``NAM_RECYCL_PARAMn`` (recycling distance and angle for each boundary, averaging period)
- Long spin-up of the father domain to reach a statistically steady boundary layer
- Two-domain runs with and without recycling from the same initial state

Validation
----------------
The figures (``plot_RECYCLING.py``) compare the runs with and without recycling: profiles of wind speed, wind direction and TKE
at several distances from the inflow boundary, and wind spectra. With recycling, the turbulence must be developed close to the
inflow boundary.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos, 128 cores per node).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   RECYCLING, 001_prep_ideal_case, 1 node / 40 cores, 5 min
   RECYCLING, 002_mesonh, 10 nodes / 1024 cores, 8 h
   RECYCLING, 004_prep_real_D2, 1 node / 20 cores, 1 h
   RECYCLING, 005_MNHD2 / 005_MNHD2_NORECY, 5 nodes / 480 cores, 18 h each

References
----------------
- Auguste, F., G. Réa, R. Paoli, C. Lac, V. Masson, and D. Cariolle, 2019: Implementation of an immersed boundary method in the Meso-NH v5.2 model: applications to an idealized urban environment. Geoscientific Model Development, 12, 2607-2633.
