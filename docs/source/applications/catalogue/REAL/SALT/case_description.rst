Sea salt aerosols in the south-west Indian Ocean (SALT)
========================================================

Case description
----------------
The SALT case simulates the emission and transport of sea salt aerosols over the south-west Indian Ocean (Madagascar and the
Mascarene Islands) for 18 h from 18 January 2018 00 UTC, during a period of strong winds associated with tropical cyclone
activity. A 25 km domain covering 4000 km x 2250 km is coupled two-way with a 5 km domain around Réunion Island; both are
initialized and forced by the ECMWF operational analyses.

The sea salt particles are emitted by the sea surface scheme of SURFEX as a function of the surface wind and transported as five
lognormal modes (``LSALT=T``). The case is the reference for the sea salt module: emission in strong winds, transport,
deposition and aerosol optical depth.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/SALT

        - :dir:`folder` 001_prep_pgd, 002_prep_nest : physiographic files
        - :dir:`folder` 003_prep_real : initial and coupling files of domain 1 (``run_prep_real``) ; SPAWNING and PREP_REAL_CASE of domain 2 (``run_spawning_fils``, ``run_prep_fils``)
        - :dir:`folder` 004_run_mesonh : three segments of 6 h (EXSEG1.nam_1/2/3, EXSEG2.nam_1/2/3)
        - :dir:`folder` 005_diag, 006_python : diagnostics and plots

   Each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, Domain 1, Domain 2
   :widths: 30, 30, 30

   Horizontal grid, 160 x 90 (25 km: 4000 km x 2250 km) centred on 17°S / 50.15°E, 50 x 50 (5 km ; ratio 5) around Réunion
   Vertical grid, 50 levels: 60 m at the ground stretched to 700 m, same
   Initial / boundary conditions, ECMWF analyses every 6 h (18 January 2018 00 UTC to 19 January 00 UTC), domain 1 (two-way)
   Integration length, 3 x 21600 s (18 h), same
   Time step, 40 s, 8 s
   Advection, CEN4TH + leapfrog / PPM_01, same
   Pressure solver, CRESI, CRESI
   Turbulence, TKEL 1D (BL89), TKEL 1D (BL89)
   Shallow / deep convection, KAFR / KAFR, KAFR / KAFR
   Cloud scheme, ICE3, ICE3
   Radiation, ECMW, ECMW
   Aerosols, sea salt (5 modes), sea salt (5 modes)

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_prep_pgd / 002_prep_nest, run_pgd / run_nest
   003_prep_real, run_prep_real ; run_spawning_fils ; run_prep_fils
   004_run_mesonh, run_mesonh (3 segments)
   005_diag, run_diag
   006_python, run_python

Specificities
----------------
**Scientific specificities**

- Sea salt emission as a function of the surface wind over a large oceanic area, in strong-wind conditions
- Transport and deposition of the sea salt modes, aerosol optical depth

**Technical specificities**

- Sea salt activated in PREP_REAL_CASE and MESONH (``LSALT=T``) with aerosol optical tables (``Table_aer_*``)
- Two-way nesting (``NDTRATIO(2)=5``) and restarts in three segments

Validation
----------------
The figures show the sea salt aerosol optical depth (SLTAOD2D), the mass and number concentrations of the five sea salt modes,
the surface wind and the potential temperature.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   SALT, prep_real (domain 1) / prep_fils, 1 node / 24 cores / 1 core, 45 min each
   SALT, mesonh (each segment), 1 node / 32 cores, 4 h

References
----------------
- :cite:t:`tulet_orilam_2005`
