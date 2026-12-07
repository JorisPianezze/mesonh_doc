Real case with spawning during the run (16JAN)
===============================================

Case description
----------------
The 16JAN case is the classical Meso-NH real-case workflow on the meteorological situation of 16 January 1998 over the
north-eastern Atlantic and western Europe, historically used in the Meso-NH tutorials (KTEST ``007_16janvier``). A 36 km domain
is initialized from the ERA-Interim reanalysis on 15 January 1998 at 12 UTC and run for 12 h; then a 9 km domain is spawned
from the 36 km output at 16 January 00 UTC and the two domains are run together (two-way nesting) for 6 more hours.

It demonstrates the complete technical pipeline of a real case: PGD and NEST_PGD for two domains, PREP_REAL_CASE from GRIB
files (initial and coupling files every 6 h), a first single-domain run, **SPAWNING of a child domain from a model output during
the simulation**, PREP_REAL_CASE of the child domain from a Meso-NH file, two-domain run and DIAG.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/16JAN

        - :dir:`folder` RUN : all the namelists and scripts (``run_pgd``, ``run_prep_real_case``, ``run_mesonh1``, ``run_spa_real``, ``run_mesonh2``, ``run_diag``)
        - :dir:`folder` PYTHON : plots

   Each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, Domain 1, Domain 2
   :widths: 30, 30, 30

   Grid, conformal projection centred on 48°N / 1°W, same
   Horizontal grid, 80 x 60 (36 km: 2880 km x 2160 km), 72 x 60 (9 km ; ratio 4)
   Vertical grid, 50 levels (60 m at the ground stretched to 700 m), same
   Initial / boundary conditions, ERA-Interim every 6 h (15 January 1998 12 UTC to 16 January 06 UTC), spawned from domain 1 at 16 January 00 UTC
   Integration length, 43200 s (run 1) + 21600 s (run 2), 21600 s (run 2)
   Time step, 120 s, 60 s
   Advection, WENO5 + RK53 / PPM_01, WENO5 + RK53 / PPM_01
   Turbulence, TKEL 1D (BL89), TKEL 1D (BL89)
   Deep / shallow convection, KAFR / KAFR, KAFR / KAFR
   Cloud scheme, KESS (warm Kessler scheme), KESS
   Radiation, ECRA, ECMW

Steps
----------------
.. csv-table::
   :header: Step, Script / namelists
   :widths: 30, 30

   PGD of the two domains + NEST, run_pgd (PRE_PGD1.nam_1 / _2 ; PRE_NEST_PGD1.nam)
   Initial and coupling files of domain 1, run_prep_real_case (PRE_REAL1.nam_1 to _4)
   Run 1 (domain 1 ; 12 h), run_mesonh1 (EXSEG1.nam_run1)
   SPAWNING + PREP_REAL_CASE of domain 2, run_spa_real (SPAWN1.nam ; PRE_REAL1.nam_dom2)
   Run 2 (two domains ; 6 h), run_mesonh2 (EXSEG1.nam_run2 ; EXSEG2.nam_run2)
   DIAG, run_diag (DIAG1.nam_1 / _2)
   Plots, PYTHON/run_python

Specificities
----------------
**Scientific specificities**

- Mid-latitude winter synoptic situation with fronts over the Atlantic and western Europe

**Technical specificities**

- Spawning of a child domain from an output of the parent run, followed by PREP_REAL_CASE with ``HATMFILETYPE='MESONH'``
- Two-way grid nesting (``NDTRATIO(2)=2``, ``XWAY(2)=2``) started from a restart of domain 1
- DIAG on pressure levels

Validation
----------------
The figures show the horizontal wind, potential temperature and water vapour on pressure levels (850 and 700 hPa) for both
domains, to check the consistency between the parent and the child domains.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   16JAN, PGD / prep_real_case, 4 cores / 20 cores, 2 h each
   16JAN, spa_real, 1 core, 20 min
   16JAN, mesonh1 / mesonh2, 1 node / 16 cores, 4 h each
   16JAN, diag, 1 node / 16 cores, 40 min

References
----------------
- :cite:t:`lac_overview_2018`
