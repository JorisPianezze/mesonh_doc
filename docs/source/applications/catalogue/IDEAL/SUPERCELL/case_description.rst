Idealized supercell (SUPERCELL)
================================

Case description
----------------
The SUPERCELL case simulates an idealized supercell thunderstorm at 500 m resolution over a 300 km x 300 km domain. The
environment is horizontally homogeneous, defined by an analytical sounding (θ\ :sub:`ground` = 300 K, moist low levels, wind
veering with height from 0.4 to about 14 m s\ :sup:`-1` in the lowest 1.5 km) in the spirit of Weisman and Klemp (1982), and
the storm is triggered by a warm bubble (+2 K centered at 1400 m, radius 10 km).

A supercell produces all hydrometeor types including large hail, and strong updrafts with intense riming. The case is therefore
used to compare the microphysics schemes of Meso-NH on deep convection: ICE4 (one-moment with hail) and LIMA with different
numbers of moments, up to a full two-moment configuration with secondary ice production processes.

.. warning::

   This case needs a ``make user`` compilation (``VER_USER=SUPERCELL``) with the routine ``set_perturb.f90`` provided in
   ``SUPERCELL/SOURCES`` (see ``integration_cases/tools/set_profile_user.sh``).

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/SUPERCELL

        - :dir:`folder` 01_prep_ideal : preparation of the initial state (``run_prep_ideal``)
        - :dir:`folder` 02_run_ICE4, 02_run_LIMA111111, 02_run_LIMA222110, 02_run_LIMA222222_JW_CIBU : one run per microphysics configuration (``run_mesonh``)
        - :dir:`folder` PYTHON : plotting script
        - :dir:`folder` SOURCES : user routine

   ``run_prep_ideal`` submits ``run_all_mesonh``, which launches the four runs.

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Idealized (applicative) case
   Dynamics, 3D non-hydrostatic (Durran equations) with thin-shell approximation
   Horizontal grid, 600 x 600 points (500 m: 300 km x 300 km)
   Vertical grid, 89 levels (manual grid): 10.9 m at the ground to 2500 m (top at 25 km)
   Initial state, analytical sounding (``CIDEAL='RSOU'``) + thermal perturbation of 2 K
   Integration length, 10800 s (3 h)
   Time step, 2 s (1 s for LIMA222222_JW_CIBU)
   Advection, CEN4TH + RKC4 (momentum) / PPM_01 (meteorological variables and scalars)
   Lateral boundary conditions, open
   Coriolis force, disabled
   Turbulence, TKEL 3D (DEAR mixing length)
   Cloud scheme, ICE4 or LIMA
   Deep convection / Shallow convection / Radiation, NONE

Declination
-------------
.. csv-table::
   :header: Configuration, Cloud scheme, Moments (c r i s g h), Description
   :widths: 25, 10, 20, 45

   SUPERCELL/02_run_ICE4, ICE4, 1 1 1 1 1 1, one-moment ICE4 with hail (``LRED=T``) ; same physics options as LIMA111111
   SUPERCELL/02_run_LIMA111111, LIMA, 1 1 1 1 1 1, LIMA used as a one-moment scheme (no aerosol activation)
   SUPERCELL/02_run_LIMA222110, LIMA, 2 2 2 1 1 0, two moments for cloud droplets / rain / ice ; one moment for snow / graupel ; no hail
   SUPERCELL/02_run_LIMA222222_JW_CIBU, LIMA, 2 2 2 2 2 2, full two-moment LIMA with hail ; new snow parameterization (``LSNOW_T``) and secondary ice production by collisional ice break-up (``LCIBU``) and raindrop shattering (``LRDSF``)

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   01_prep_ideal, run_prep_ideal
   02_run_*, run_mesonh (submitted by run_all_mesonh)
   PYTHON, run_python

Specificities
----------------
**Scientific specificities**

- Isolated supercell with rotating updraft, anvil, hail and heavy precipitation
- Comparison of microphysics complexity (number of moments, hail, secondary ice production)

**Technical specificities**

- Large grid (600 x 600 x 89 points) requiring about 20 nodes
- Process splitting of LIMA (``LPTSPLIT=T``) and adjustment (``LADJ=T``)
- Thermal bubble defined in ``NAM_PERT_PRE`` and user routine ``set_perturb.f90``

Validation
----------------
The figures compare the four microphysics configurations: accumulated and instantaneous surface precipitation for each
hydrometeor (rain, snow, graupel, hail), liquid and ice water contents, mixing ratios and number concentrations of the
hydrometeors, temperature and potential temperature in vertical cross-sections through the storm.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos, 128 cores per node).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   SUPERCELL, 01_prep_ideal, 1 node / 128 cores, 5 min
   SUPERCELL, ICE4 / LIMA111111 / LIMA222110, 20 nodes / 2560 cores, 2 h each
   SUPERCELL, LIMA222222_JW_CIBU, 20 nodes / 2560 cores, 12 h

References
----------------
- :cite:t:`vie_lima_2016` (LIMA)
- :cite:t:`pinty_mixed-phase_1998` (ICE3/ICE4)
- Weisman, M. L., and J. B. Klemp, 1982: The dependence of numerically simulated convective storms on vertical wind shear and buoyancy. Monthly Weather Review, 110, 504-520.
