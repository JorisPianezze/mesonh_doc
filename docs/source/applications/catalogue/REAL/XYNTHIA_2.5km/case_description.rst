Storm Xynthia (XYNTHIA_2.5km)
==============================

Case description
----------------
The XYNTHIA_2.5km case simulates the passage of the extratropical storm Xynthia over south-western France on 27 February 2010,
from 12 UTC to 21 UTC, with a single domain of 562 km x 562 km at 2.5 km resolution centred on the Midi-Pyrénées region. The model
is initialized and coupled every 3 h with ALADIN forecasts.

Storm Xynthia caused very strong winds and a storm surge on the French Atlantic coast. In this catalogue, the case is a
convection-permitting real case with strong synoptic forcing, used both as a reference configuration and as a **technical test
of the radiation computed on aggregated columns** (``NRAD_AGG``): the RUN_AGG4 variant computes the radiation on groups of
4 x 4 columns, which reduces its cost, and must give results close to RUN.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/XYNTHIA_2.5km

        - :dir:`folder` RUN : reference configuration (``run_pgd``, ``run_prep_real_case``, ``run_mesonh``)
        - :dir:`folder` RUN_AGG4 : same with radiation on aggregated columns
        - :dir:`folder` PYTHON : plots

   Each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Real case
   Grid, conformal projection centred on 44.1°N / 1.47°E
   Horizontal grid, 225 x 225 points (2.5 km: 562 km x 562 km)
   Vertical grid, 46 levels (manual grid: 18 m at the ground)
   Initial / boundary conditions, ALADIN forecasts every 3 h (27 February 2010 12 UTC to 21 UTC)
   Integration length, 32400 s (9 h)
   Time step, 4 s
   Advection, CEN4TH + RKC4 (momentum) / PPM_01
   Lateral boundary conditions, open
   Turbulence, TKEL 1D (BL89)
   Shallow convection, EDKF
   Cloud scheme, ICE3
   Radiation, ECMW (every 900 s)
   Deep convection, NONE
   Surface, SURFEX (ISBA ; TEB ; sea)

Declination
-------------
.. csv-table::
   :header: Configuration, Description
   :widths: 30, 50

   XYNTHIA_2.5km/RUN, reference (radiation of the cloudy columns every 300 s)
   XYNTHIA_2.5km/RUN_AGG4, radiation computed on aggregated columns (``NRAD_AGG=4``) ; ``NHALO=3``

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   PGD, run_pgd
   Initial and coupling files (ALADIN), run_prep_real_case
   Run, run_mesonh
   Plots, PYTHON/run_python

Specificities
----------------
**Scientific specificities**

- Extratropical storm with strong winds and frontal precipitation over south-western France

**Technical specificities**

- ALADIN GRIB files as initial and coupling files
- Radiation on aggregated columns (``NRAD_AGG``) compared with the reference

Validation
----------------
The figures show the wind (large-scale and simulated), the potential temperature, the TKE and the downward long-wave flux, to
compare RUN and RUN_AGG4.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   RUN / RUN_AGG4, prep_real_case, 5 nodes / 200 cores, 4 h
   RUN / RUN_AGG4, mesonh, 10 nodes / 320 cores, 3 h

References
----------------
- :cite:t:`lac_overview_2018`
