Density current (COLD_BUBBLE)
==============================

Case description
----------------
The COLD_BUBBLE case is the benchmark density current of Straka et al. (1993): a cold bubble (temperature anomaly of about
-15 K, here an amplitude of -16.2 K on θ) of elliptic shape (4 km x 2 km radii) is released at 3 km height in a neutral
atmosphere at rest (θ = 300 K). The bubble falls, hits the ground and spreads as two symmetric density currents whose heads
develop Kelvin-Helmholtz rotors.

The case is a classical test of the non-linear, non-hydrostatic dynamics and of the advection schemes: the position of the front
after 900 s and the structure of the rotors are well documented in the literature for 50 m resolution. It runs in a few
minutes on one core.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/COLD_BUBBLE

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
   Dynamics, Non-hydrostatic compressible (Durran) equations
   Horizontal grid, 1024 x 1 points (50 m: 51.2 km)
   Vertical grid, 128 levels with 50 m spacing (6.4 km)
   Initial state, constant profiles (``CIDEAL='CSTN'``): θ = 300 K and no wind + cold perturbation (``NAM_PERT_PRE``)
   Integration length, 900 s (15 min)
   Time step, 0.5 s
   Advection, CEN4TH + leapfrog (momentum) / PPM_01 (meteorological variables)
   Pressure solver, CRESI
   Lateral boundary conditions, cyclic (in the run)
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

- Cold bubble (θ' = -16.2 K) centered at 3000 m with radii of 4000 m (x) and 2000 m (z), in a neutral atmosphere at rest
- Formation of two symmetric gravity currents with Kelvin-Helmholtz instabilities at their heads
- Dry dynamics without any physical parameterization

**Technical specificities**

- 2D configuration (``NJMAX=1``), 1024 x 128 points
- Perturbation defined in ``NAM_PERT_PRE`` (``CPERT_KIND='TH'``)
- Leapfrog time scheme for momentum (``CTEMP_SCHEME='LEFR'``)

Validation
----------------
The figures show vertical cross-sections of the potential temperature, horizontal and vertical velocity at different times.
They are compared with the reference solution of Straka et al. (1993): front located at about 15 km from the centre after
900 s, with three rotors behind it.

Numerical resources
--------------------
1 core, a few minutes (local case).

References
----------------
- Straka, J. M., R. B. Wilhelmson, L. J. Wicker, J. R. Anderson, and K. K. Droegemeier, 1993: Numerical solutions of a non-linear density current: A benchmark solution and comparisons. International Journal for Numerical Methods in Fluids, 17, 1-22.
