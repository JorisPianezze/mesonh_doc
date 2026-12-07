Heavy precipitation in the Alps, MAP IOP2a (KMAP)
==================================================

Case description
----------------
The KMAP case simulates the heavy precipitation event observed over the Lago Maggiore area (southern Alps) on 17 September 1999
during the Intensive Observation Period 2a of the Mesoscale Alpine Programme (MAP). Three two-way nested domains at 32 km,
8 km and 2 km are initialized at 12 UTC from the ECMWF analyses and run for 12 h.

MAP IOP2a is a reference case of orographic deep convection for Meso-NH (:cite:t:`richard_highresolution_2003`,
:cite:t:`lascaux_numerical_2006`): it tests the triple nesting from the synoptic scale to the convection-permitting scale, with
the deep convection parameterization (KAFR) on the two coarse domains and explicit convection on the 2 km domain.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/KMAP

        - :dir:`folder` RUN : all the namelists and scripts (``run_pgd``, ``run_prep_real_case``, ``run_spa_real``, ``run_mesonh``, ``run_diag``)
        - :dir:`folder` PYTHON : plots

   Each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, Domain 1, Domain 2, Domain 3
   :widths: 25, 25, 25, 25

   Grid, polar stereographic projection centred on 45°N / 5°E, same, same
   Horizontal grid, 150 x 150 (32 km), 144 x 144 (8 km ; ratio 4), 160 x 160 (2 km ; ratio 4)
   Vertical grid, 50 levels: 60 m at the ground stretched to 600 m, same, same
   Initial / boundary conditions, ECMWF analyses (17 September 1999 12 UTC to 18 September 00 UTC), domain 1, domain 2
   Integration length, 43200 s (12 h), same, same
   Time step, 5 s, 2.5 s, 1.25 s
   Advection, WENO5 + RK53 / PPM_01, same, same
   Turbulence, TKEL 1D (BL89), same, same
   Deep / shallow convection, KAFR / NONE, KAFR / NONE, NONE / EDKF
   Cloud scheme, ICE3, ICE3, ICE3
   Radiation, ECRA, ECRA, ECRA
   Equation system, anelastic (LHE), same, same

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   PGD of the 3 domains + NEST, run_pgd
   Initial and coupling files of domain 1, run_prep_real_case
   SPAWNING + PREP_REAL_CASE of domains 2 and 3, run_spa_real
   Run, run_mesonh
   Diagnostics, run_diag
   Plots, PYTHON/run_python

Specificities
----------------
**Scientific specificities**

- Orographically forced deep convection and heavy precipitation on the southern slopes of the Alps
- Transition from parameterized to explicit convection across the nested domains

**Technical specificities**

- Three two-way nested domains (``NDTRATIO=2``) run together
- ecRad radiation scheme on all domains

Validation
----------------
The figures show the simulated radar reflectivity, to be compared with the radar observations of the event (location and
intensity of the precipitation over the Lago Maggiore area).

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   KMAP, prep_real_case, 2 nodes / 20 cores, 4 h
   KMAP, mesonh, 4 nodes / 64 cores, 15 h

References
----------------
- :cite:t:`richard_highresolution_2003`
- :cite:t:`lascaux_numerical_2006`
- :cite:t:`stein_high-resolution_2000`
