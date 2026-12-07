Idealized tropical cyclone with ocean coupling (CYCLONE)
=========================================================

Case description
----------------
The CYCLONE case simulates a mature tropical cyclone over the ocean at 4 km resolution during 48 h. The large-scale environment
is idealized: horizontally homogeneous tropical sounding at rest over a sea of uniform temperature (301.75 K), on a real
projection (240 x 240 points around 20°S, 60°E). An axisymmetric vortex is then inserted with the **vortex bogussing** of
PREP_REAL_CASE (``NAM_HURR_CONF``, ``LBOGUSSING=T``: maximum surface wind 65 m s\ :sup:`-1` at 50 km from the centre), and
the sea surface temperature becomes prognostic, computed by a 1D oceanic mixed-layer model initialized with a uniform
climatological profile (WOA2005, austral summer).

It is the reference case for tropical cyclones in Meso-NH: bogus vortex, sea surface fluxes in strong winds (ECUME), and the
negative feedback of the oceanic cooling (cold wake) on the intensity of the cyclone.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/CYCLONE

        - :dir:`folder` RUN : all the namelists and scripts (``run_pgd``, ``run_prep_ideal``, ``run_prep_real_case``, ``run_mesonh``, ``run_mesonh2``, ``run_diag``)
        - :dir:`folder` PYTHON : plots

   Each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Real-type case on an idealized environment
   Grid, Mercator projection centred on 20°S / 60°E (``LCARTESIAN=F``)
   Horizontal grid, 240 x 240 points (4 km: 960 km x 960 km)
   Vertical grid, 70 levels: 25 m at the ground stretched to 800 m
   Initial state, homogeneous sounding (PREP_IDEAL_CASE) + bogus vortex (PREP_REAL_CASE)
   Integration length, 2 x 86400 s (48 h: start A + restart B)
   Time step, 5 s
   Advection, CEN4TH + leapfrog (momentum) / PPM_01
   Lateral boundary conditions, open
   Turbulence, TKEL 1D (BL89)
   Shallow convection, KAFR
   Cloud scheme, ICE3
   Radiation, ECMW
   Deep convection, NONE
   Surface, sea (SEAFLX) with ECUME fluxes and prognostic SST (1D oceanic mixed layer)

Steps
----------------
.. csv-table::
   :header: Step, Script / namelists
   :widths: 30, 30

   PGD, run_pgd (PRE_PGD1.nam)
   Idealized environment, run_prep_ideal (PRE_IDEA1.nam_04km_00 and _48)
   Bogus vortex and ocean, run_prep_real_case (PRE_REAL1.nam_04km_CB_START_* and CL48)
   First 24 h, run_mesonh (EXSEG1.nam_StartA)
   Next 24 h, run_mesonh2 (EXSEG1.nam_RestartB)
   Diagnostics, run_diag / run_diag2
   Plots, PYTHON/run_python

Specificities
----------------
**Scientific specificities**

- Mature tropical cyclone (inner core, eyewall, spiral bands) over a warm ocean
- Air-sea fluxes in cyclonic winds and oceanic cold wake

**Technical specificities**

- Vortex bogussing in PREP_REAL_CASE (``NAM_HURR_CONF``) applied on an idealized state
- 1D oceanic model under the sea surface (``LPROGSST=T``) initialized from a NetCDF climatology (``LOCEAN_MERCATOR=T``)
- ECUME sea surface flux parameterization (``CSEA_FLUX='ECUME'``)
- 48 h run in two segments with restart

Validation
----------------
The figures show the mean sea level pressure, the surface wind, the simulated radar reflectivity and the sea surface temperature
(cold wake), to check the track, the intensity and the structure of the cyclone.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   CYCLONE, PGD / prep_ideal / prep_real, 4 cores / 2 nodes - 40 cores / 1 core, 2 h / 1 h / 2 h
   CYCLONE, mesonh (each segment), 24 nodes / 768 cores, 4 h
   CYCLONE, diag, 4 nodes / 256 cores, 1 h to 2 h

References
----------------
- :cite:t:`holland_analytic_1980`
- :cite:t:`pianezze_new_2018`
- :cite:t:`belamari_report_2005` (ECUME)
- :cite:t:`gaspar_simple_1990` (1D ocean)
