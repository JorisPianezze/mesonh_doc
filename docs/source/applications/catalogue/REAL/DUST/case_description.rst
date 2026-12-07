Saharan dust over West Africa (DUST)
=====================================

Case description
----------------
The DUST case simulates the emission and transport of mineral dust over West Africa (domain of 900 km x 900 km centred on
14°N, 16°W, Senegal and the Atlantic coast) for three days, from 24 to 27 September 2000. Dust is emitted by the land surface
scheme of SURFEX according to the surface wind and the soil properties (DEAD scheme) and transported by the atmosphere as three
lognormal modes (``LDUST=T``), with the ECMWF operational analyses as initial and boundary conditions.

It is the reference real case for the dust module (:cite:t:`grini_dusty_2006`): emission, transport, dry deposition and
interaction with radiation, in a configuration close to that used for dust forecasting at 30 km resolution.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/DUST

        - :dir:`folder` RUN : all the namelists and scripts (``run_pgd``, ``run_prep_real_case``, ``run_mesonh1`` to ``run_mesonh3``) and the aerosol optical tables
        - :dir:`folder` PYTHON : plots

   Each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Real case
   Horizontal grid, 30 x 30 points (30 km: 900 km x 900 km) centred on 14°N / 16°W
   Vertical grid, 30 levels: 100 m at the ground stretched to 3000 m
   Initial / boundary conditions, ECMWF operational analyses every 6 h (24 to 27 September 2000)
   Integration length, 3 x 86400 s (72 h in three segments)
   Time step, 120 s
   Advection, WENO5 + RK53 (momentum) / PPM_01 (meteorological variables and scalars)
   Lateral boundary conditions, open
   Turbulence, TKEL 1D (BL89)
   Shallow / deep convection, KAFR / KAFR
   Cloud scheme, ICE3
   Radiation, ECMW
   Surface, SURFEX with dust emission
   Aerosols, dust (3 lognormal modes)

Steps
----------------
.. csv-table::
   :header: Step, Script / namelists
   :widths: 30, 30

   PGD, run_pgd (PRE_PGD1.nam)
   Initial and coupling files, run_prep_real_case (PRE_REAL1.nam.YYYYMMDD.HH)
   Day 1 / 2 / 3, run_mesonh1 / run_mesonh2 / run_mesonh3 (EXSEG1.nam.1 / .2 / .3)
   Plots, PYTHON/run_python

Specificities
----------------
**Scientific specificities**

- Dust emission by saltation and sandblasting over arid surfaces, transport over the Atlantic
- Dust deposition and radiative effect

**Technical specificities**

- Dust activated in PREP_REAL_CASE and MESONH (``NAM_DUST``, ``LDUST=T``)
- Aerosol optical properties tables (``Table_aer_*_aclib1.csv``)
- 72 h simulation in three restarted segments of 24 h

Validation
----------------
The figures show the dust emission fluxes of the three modes (F_DST001P1, F_DST002P1, F_DST003P1).

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   DUST, PGD, 1 core, 1 h
   DUST, prep_real_case, 1 node / 16 cores, 4 h
   DUST, mesonh (each segment), 1 node / 16 cores, 10 h

References
----------------
- :cite:t:`grini_dusty_2006`
