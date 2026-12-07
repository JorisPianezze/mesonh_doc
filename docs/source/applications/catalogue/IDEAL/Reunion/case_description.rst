Idealized flow over Réunion Island (Reunion)
=============================================

Case description
----------------
The Reunion case simulates an idealized flow over the real orography of Réunion Island (Indian Ocean, summits above 3000 m) at
1.5 km resolution. The physiographic data (orography, land cover) are prepared by PREP_PGD from the standard databases, but the
atmosphere is initialized by PREP_IDEAL_CASE with horizontally homogeneous profiles (``CIDEAL='CSTN'``): θ = 300 K at the
ground, stratification N = 0.007 then 0.01 s\ :sup:`-1`, southerly wind of 15 m s\ :sup:`-1` at the ground increasing to
20 m s\ :sup:`-1` at 1 km.

It is the intermediate step between idealized and real cases: it tests PREP_IDEAL_CASE on a **non-Cartesian (conformal
projection) grid with a real PGD file**, the surface schemes of SURFEX and the full physics (radiation, microphysics, 1D
turbulence) over a steep island. It is part of the historical KTEST suite (also available in
``examples/test_cases/004_Reunion``).

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/Reunion

        - :dir:`folder` 001_prep_pgd : physiographic file (``run_prep_pgd_xyz``)
        - :dir:`folder` 002_prep_ideal : initial state (``run_prep_ideal_case_xyz``)
        - :dir:`folder` 003_mesonh : run (``run_mesonh_xyz``)
        - :dir:`folder` 004_diag : diagnostics, interpolation at 1500 m altitude (``run_diag_xyz``)
        - :dir:`folder` 005_python : plots (``run_python``)

   The different steps must be performed in the order indicated by the directory numbers (or with ``make``).

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Idealized (applicative) case
   Grid, conformal projection (``LCARTESIAN=F``) centred on 21.1°S / 55.5°E
   Horizontal grid, 72 x 80 points (1.5 km: 108 km x 120 km)
   Vertical grid, 50 levels: 50 m at the ground stretched to 700 m
   Physiography, PREP_PGD (real orography and land cover)
   Initial state, constant profiles (``CIDEAL='CSTN'``) ; dry atmosphere
   Equation system, anelastic (``CEQNSYS='LHE'``)
   Integration length, 1200 s (20 min)
   Time step, 5 s
   Advection, CEN4TH + RKC4 (momentum) / PPM_01
   Pressure solver, CRESI
   Lateral boundary conditions, open
   Coriolis force, disabled
   Turbulence, TKEL 1D (BL89)
   Cloud scheme, ICE3
   Radiation, ECMW
   Deep convection, NONE
   Surface, SURFEX (ISBA / sea fluxes) on the real physiography

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_prep_pgd, run_prep_pgd_xyz
   002_prep_ideal, run_prep_ideal_case_xyz
   003_mesonh, run_mesonh_xyz
   004_diag, run_diag_xyz
   005_python, run_python

Specificities
----------------
**Scientific specificities**

- Flow around and over a steep tropical island, with land-sea contrasts in the surface fluxes

**Technical specificities**

- Idealized atmosphere on a real physiographic file: PREP_IDEAL_CASE reads the PGD file (``CINIFILEPGD``)
- Conformal projection grid (non-Cartesian) prepared by PREP_PGD
- DIAG step with interpolation on an iso-altitude level (``LISOAL``, 1500 m)
- Time series of domain-averaged quantities over land and over sea

Validation
----------------
The figures show horizontal fields of wind, potential temperature and pressure at 1500 m altitude and time series of the
potential temperature, water vapour, vertical velocity and pressure averaged over the whole domain, over land and over sea.

Numerical resources
--------------------
1 core, a few minutes (local case).

References
----------------
- :cite:t:`lac_overview_2018`
