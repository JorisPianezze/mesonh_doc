2D mountain flow (2Drelief)
============================

Case description
----------------
The 2Drelief case simulates a two-dimensional flow over an isolated bell-shaped (Witch of Agnesi) ridge, 500 m high with a
half-width of 10 km, discretized with a 5 km grid. The atmosphere is initialized from a sounding (θ = 285 K at the ground, stable
stratification, logarithmic-like wind profile of about 5 m s\ :sup:`-1` at 20 m increasing with height, moist low levels).

It is the simplest Meso-NH test of the dynamical core over orography: terrain-following coordinate, open lateral boundaries
with a 2D (x-z) domain, absorbing layer at the top, and the 3D turbulence scheme on a non-flat terrain. It is part of the
historical KTEST suite (also available in ``examples/test_cases/001_2Drelief``) and runs in a few minutes.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/2Drelief

        - :dir:`folder` 001_prep_ideal : directory to prepare the initial condition (``run_prep_ideal_case_xyz``)
        - :dir:`folder` 002_mesonh : directory to run the model (``run_mesonh_xyz``)
        - :dir:`folder` 003_python : directory to plot the figures (``run_python``)

   The different steps must be performed in the order indicated by the directory numbers (or with ``make``).

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Idealized (academic) case
   Dynamics, Non-hydrostatic compressible (Durran equations)
   Horizontal grid, 256 x 1 points (5000 m)
   Vertical grid, 48 levels: 40 m at the ground stretched (10 %) up to 500 m near the top
   Orography, bell-shaped ridge (``CZS='BELL'``): height 500 m and half-width 10 km
   Initial state, sounding (``CIDEAL='RSOU'``)
   Integration length, 10800 s (3 h)
   Time step, 60 s
   Advection, CEN4TH + RKC4 (momentum) / PPM_01 (meteorological variables)
   Lateral boundary conditions, open in x / cyclic in y
   Coriolis force, disabled
   Turbulence, TKEL 3D (DELT mixing length)
   Cloud scheme / Convection / Radiation, NONE

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_prep_ideal, run_prep_ideal_case_xyz
   002_mesonh, run_mesonh_xyz
   003_python, run_python

Specificities
----------------
**Scientific specificities**

- 2D stratified flow over a bell-shaped ridge: generation of hydrostatic mountain waves and downslope acceleration
- Water vapour transported as a passive variable (no microphysics)

**Technical specificities**

- 2D domain (``NJMAX=1``) with open boundary conditions in the flow direction and cyclic in y
- Terrain-following coordinate with a stretched vertical grid (``NAM_VER_GRID``)
- Rayleigh damping layer at the top of the model (``XALKTOP=0.005``, ``XALZBOT=12570 m``)
- 3D turbulence scheme in a 2D configuration

Validation
----------------
The figures (``plot_2DRelief.py``) show vertical cross-sections of the horizontal wind, potential temperature, vertical velocity
and water vapour mixing ratio at different times. They are used to check that the mountain wave develops above the ridge
without spurious reflection at the top or at the lateral boundaries.

Numerical resources
--------------------
1 core, a few minutes (local case).

References
----------------
- :cite:t:`lafore_meso-nh_1998`
