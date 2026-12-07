2D orographic cloud with LIMA (LIMA_2D)
========================================

Case description
----------------
The LIMA_2D case simulates a 2D moist flow (U = 15 m s\ :sup:`-1`, near-saturated low levels with 95 % relative humidity,
θ = 275 K at the ground) over a large mountain of Schär type (``CZS='SCHA'``, maximum height 1500 m) with a 5 km grid. The forced
ascent produces a mixed-phase orographic cloud and precipitation on the upwind slope.

It is a cheap 2D test of the two-moment microphysics scheme LIMA :cite:p:`vie_lima_2016` with aerosol activation (one CCN
mode), ice nucleation (one IFN mode), homogeneous freezing and sedimentation, **without saturation adjustment** (``LADJ=F``).
The two runs differ by the treatment of supersaturation: diagnostic, or prognostic (``LSPRO=T``,
:cite:t:`thouron_supersaturation_2012`).

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/LIMA_2D

        - :dir:`folder` 001_prep_ideal_case : initial state (``run_prep_ideal_case_xyz``)
        - :dir:`folder` 002_mesonh_LSPRO : run with prognostic supersaturation (``run_mesonh_xyz``)
        - :dir:`folder` 002_mesonh_NOLADJ : run with diagnostic supersaturation (``run_mesonh_xyz``)
        - :dir:`folder` 004_python : plots (``run_python``)

   The different steps must be performed in the order indicated by the directory numbers (or with ``make``).

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Idealized (applicative) case
   Dynamics, 2D non-hydrostatic (Durran equations)
   Horizontal grid, 180 x 1 points (5 km: 900 km)
   Vertical grid, 50 levels: 60 m at the ground stretched to 7500 m near the top
   Orography, Schär-type mountain (``CZS='SCHA'``) of 1500 m
   Initial state, sounding (``CIDEAL='RSOU'``): U = 15 m/s and RH = 95 % near the ground
   Integration length, 3600 s (1 h)
   Time step, 10 s
   Advection, CEN4TH + leapfrog (momentum) / PPM_01 (meteorological variables and scalars)
   Pressure solver, CRESI
   Lateral boundary conditions, open in x / cyclic in y
   Coriolis force, disabled
   Turbulence, TKEL 3D (DELT mixing length)
   Cloud scheme, LIMA (``LADJ=F``)
   Deep convection / Shallow convection / Radiation, NONE

Declination
-------------
.. csv-table::
   :header: Configuration, Description
   :widths: 30, 50

   LIMA_2D/002_mesonh_LSPRO, LIMA without adjustment and with prognostic supersaturation (``LSPRO=T``)
   LIMA_2D/002_mesonh_NOLADJ, LIMA without adjustment and with diagnostic supersaturation (``LSPRO=F``)

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_prep_ideal_case, run_prep_ideal_case_xyz
   002_mesonh_LSPRO / 002_mesonh_NOLADJ, run_mesonh_xyz
   004_python, run_python

Specificities
----------------
**Scientific specificities**

- Orographic mixed-phase cloud forced by a large mountain
- Explicit activation of CCN and nucleation of IFN (one mode each), homogeneous freezing
- Condensation computed from the supersaturation instead of a saturation adjustment

**Technical specificities**

- 2D configuration (``NJMAX=1``) with Schär-type orography (``CZS='SCHA'``, ``NEXPX=3``)
- ``LADJ=F`` in both runs ; ``LSPRO`` switches between diagnostic and prognostic supersaturation

Validation
----------------
The figures show, for each run, vertical cross-sections over the mountain of the ice water content and ice concentration, snow
and graupel water contents, and of the concentrations of free and nucleated IFN. They are used to check the ice phase of LIMA
(nucleation, growth, precipitation) and the consistency between diagnostic and prognostic supersaturation.

Numerical resources
--------------------
1 core, a few minutes (local case).

References
----------------
- :cite:t:`vie_lima_2016`
- :cite:t:`thouron_supersaturation_2012`
- Schär, C., D. Leuenberger, O. Fuhrer, D. Lüthi, and C. Girard, 2002: A new terrain-following vertical coordinate formulation for atmospheric prediction models. Monthly Weather Review, 130, 2459-2480.
