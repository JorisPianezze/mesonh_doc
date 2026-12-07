Wildland fire spread with Blaze (BLAZE)
========================================

Case description
----------------
The BLAZE cases test **Meso-NH/Blaze**, the fire spread model embedded in Meso-NH. Blaze propagates a fire front on a refined
fire mesh (level-set method, rate of spread from a fuel model) and exchanges heat and water vapour fluxes with the atmosphere,
which in turn provides the near-surface wind that drives the spread. The fuel properties are given by a fuel map
(``FuelMap.nc``) generated with the ``pyrolib`` Python library.

The cases are designed around the user's use of the model with default numerical settings, and cover the three coupling modes of
Blaze (``CFIRE_CPL_MODE``) on a flat terrain, plus a spread on a constant slope:

- ``2WAYCPL``: full two-way coupling between the fire and the atmosphere;
- ``ATM2FIR``: the atmosphere drives the fire, without feedback of the fire on the atmosphere;
- ``FIR2ATM``: "fire replay" mode, a prescribed fire evolution forces the atmosphere.

.. warning::

   ``pyrolib`` (>= 0.5.1) must be available to build the fuel map (``fuelmap.py`` for the local cases, ``ConstantSlope.py``
   for BLAZE_OROG). The scripts activate ``~/virtualenvs/pyrolib`` and ``~/virtualenvs/MNHPY`` when they exist (see
   ``local/BLAZE/README.md``).

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/BLAZE

        - :dir:`folder` 01_flat_2WC, 02_flat_A2F, 03_flat_F2A : one directory per coupling mode, each with 01_prep_ideal_case, 02_mesonh, 03_python
        - ``run_all_tests.sh`` / ``clean_all_tests.sh`` : run / clean the three tests ; ``README.md`` : description

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/BLAZE_OROG

        - :dir:`folder` 01_prep_ideal_case : fuel map on a constant slope and initial state (``run_prep``)
        - :dir:`folder` 02_mesonh : run (``run_mesonh``)
        - :dir:`folder` 03_python : plots (``run_python``)

   Each local test is run with ``make`` (or ``run_test.sh``) in its directory.

Configuration
----------------
.. csv-table::
   :header: Parameter, Local (BLAZE/0*_flat_*), HPC (BLAZE_OROG)
   :widths: 30, 30, 30

   Horizontal grid, 100 x 50 points (25 m: 2.5 km x 1.25 km), 200 x 30 points (25 m: 5 km x 750 m)
   Vertical grid, 30 levels: 10 m at the ground stretched to 50 m, 80 levels: 10 m at the ground stretched to 200 m
   Orography, flat, constant slope (``CZS='DATA'``)
   Fire mesh refinement, 5 x 5 sub-cells per atmospheric cell, 10 x 10
   Coupling mode, 2WAYCPL / ATM2FIR / FIR2ATM, ATM2FIR
   Initial state, constant profiles (``CIDEAL='CSTN'``), same
   Integration length, 600 s, 9000 s (2.5 h)
   Time step, 1 s (2 s for A2F), 1 s
   Advection (momentum), WENO3 + RK53, CEN4TH + RKC4
   Lateral boundary conditions, open, open
   Turbulence / Cloud scheme / Radiation, NONE, NONE
   Surface, SURFEX (``CSURF='EXTE'``) + Blaze fuel map, same

Declination
-------------
.. csv-table::
   :header: Configuration, Coupling mode, Description
   :widths: 30, 20, 50

   BLAZE/01_flat_2WC, 2WAYCPL, flat terrain: two-way coupled fire and atmosphere
   BLAZE/02_flat_A2F, ATM2FIR, flat terrain: fire forced by the atmosphere (one-way)
   BLAZE/03_flat_F2A, FIR2ATM, flat terrain: atmosphere forced by a prescribed fire (fire replay)
   BLAZE_OROG, ATM2FIR, fire spread on a constant slope ; finer fire mesh ; longer run

Steps
----------------
.. csv-table::
   :header: Step, Script (local / hpc)
   :widths: 30, 30

   01_prep_ideal_case, run_prep (fuel map + PREP_IDEAL_CASE)
   02_mesonh, run_test / run_mesonh
   03_python, run_python

Specificities
----------------
**Scientific specificities**

- Fire front propagation driven by the near-surface wind and the terrain slope
- Heat and water vapour fluxes released by the fire into the atmosphere (fire-induced convection) in the coupled modes

**Technical specificities**

- Fire mesh refined with respect to the atmospheric mesh (``NREFINX``, ``NREFINY`` in ``NAM_FIREn``)
- Fuel map built with ``pyrolib`` before PREP_IDEAL_CASE
- No turbulence scheme (default user settings of Blaze test cases)
- Very short local tests (600 s), parallelization tested with the HPC case

Validation
----------------
The figures show the fire front (burning map BMAP / FMBMAP), the rate of spread (FMROS), the fire heat fluxes (FMFLUXHDH,
FMFLUXHDW), the wind seen by the fire (FMWINDU, FMWINDV, FMWINDW) and the potential temperature plume. They are used to check
the shape and speed of the front and the consistency between coupling modes.

Numerical resources
--------------------
.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   BLAZE (each test), prep + run, 1 core, a few minutes
   BLAZE_OROG, 01_prep_ideal_case, 1 node / 4 cores, 20 min
   BLAZE_OROG, 02_mesonh, 1 node / 128 cores, 5 h 20

References
----------------
- :cite:t:`santoni_wildland_2011`
- Costes, A., M. C. Rochoux, C. Lac, and V. Masson, 2021: Subgrid-scale fire front reconstruction for ensemble coupled atmosphere-fire simulations of the FireFlux I experiment in the Meso-NH Blaze model. Fire Safety Journal, 126, 103475.
