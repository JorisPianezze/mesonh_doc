3D mountain flow (3Drelief)
============================

Case description
----------------
The 3Drelief case simulates a three-dimensional flow over an isolated bell-shaped hill (height 1000 m, half-width 10 km) with a
2 km grid. The atmosphere is initialized with constant values: θ = 285 K at the ground, Brunt-Väisälä frequency
N = 0.01 s\ :sup:`-1` and uniform wind U = 10 m s\ :sup:`-1`, so that the non-dimensional mountain height Nh/U is equal to 1.
In this regime the flow partly goes around the obstacle (flow splitting) and partly over it, generating 3D gravity waves.

Compared to 2Drelief, it tests the dynamical core in 3D with the **anelastic (Lipps and Hemler) system with the Boussinesq
approximation**, open boundary conditions on the four sides with horizontal relaxation, and no physical parameterization at all.
It is part of the historical KTEST suite (also available in ``examples/test_cases/002_3Drelief``).

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/3Drelief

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
   Dynamics, Non-hydrostatic anelastic (``CEQNSYS='LHE'``) with Boussinesq approximation
   Horizontal grid, 128 x 96 points (2000 m)
   Vertical grid, 72 levels with constant 250 m spacing (top at 18 km)
   Orography, bell-shaped hill (``CZS='BELL'``): height 1000 m and half-width 10 km
   Initial state, constant profiles (``CIDEAL='CSTN'``): U = 10 m/s and N = 0.01 1/s
   Integration length, 10000 s (2.8 h)
   Time step, 80 s
   Advection, CEN4TH + RKC4 (momentum) / PPM_01 (meteorological variables)
   Pressure solver, CRESI
   Lateral boundary conditions, open on all sides
   Coriolis force, disabled
   Turbulence / Cloud scheme / Convection / Radiation, NONE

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

- 3D stratified flow over an isolated hill at Nh/U = 1: flow splitting and 3D mountain waves
- Dry adiabatic dynamics (no turbulence, no physics)

**Technical specificities**

- Anelastic Lipps-Hemler equation system with Boussinesq approximation (``LBOUSS=T``)
- Open lateral boundary conditions with horizontal relaxation (``LHORELAX_UVWTH=T``, rim of 6 x 3 points)
- Vertical relaxation in the upper absorbing layer (``LVE_RELAX=T``, ``XALZBOT=12570 m``)

Validation
----------------
The figures show horizontal and vertical cross-sections of the wind components (U, V, W) around the hill. They are used to check
the 3D wave pattern above the hill, the flow deflection around it and the absence of spurious reflections at the boundaries.

Numerical resources
--------------------
1 core, a few minutes (local case).

References
----------------
- :cite:t:`lafore_meso-nh_1998`
