Wind turbines: fast tests (EOLIENNE_FAST)
==========================================

Case description
----------------
Meso-NH can represent wind turbines in LES with three methods of increasing complexity (``CMETH_EOL`` in ``NAM_EOL``):

- **ADNR** (Actuator Disk Non-Rotating): the rotor is a disk applying a thrust force deduced from a thrust coefficient;
- **ADR** (Actuator Disk Rotating): the disk is divided into blade elements and applies lift and drag forces computed from the
  blade and airfoil characteristics, including the wake rotation;
- **ALM** (Actuator Line Method): each blade is a rotating line of blade elements (Joulin et al., 2020).

The EOLIENNE_FAST cases are minimal configurations (10 x 10 x 10 points, 10 s of simulation) of the ADNR and ALM methods. They are
not meant to produce physical results but to **check quickly that the wind turbine code runs and that the turbines rotate**
(debugging, non-regression on a workstation). The physical cases are EOLIENNE-ADNR, EOLIENNE-ADR and EOLIENNE-ALM.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/EOLIENNE_FAST

        - :dir:`folder` ADNR, ALM : one directory per method, each with 001_prep_ideal (``run_prep_ideal_xyz``) and 002_mesonh (``run_mesonh_xyz``, turbine description in ``data_*.csv``)

   ``make`` at the top of EOLIENNE_FAST runs both methods. There is no plotting step.

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Idealized (applicative) case
   Horizontal grid, 10 x 10 points (100 m)
   Vertical grid, 10 levels with constant 100 m spacing
   Initial state, sounding (``CIDEAL='RSOU'``) with large-scale forcing (``LFORCING=T``)
   Integration length, 10 s
   Time step, 1 s (ADNR) / 0.1 s (ALM)
   Advection, CEN4TH + RKC4 (momentum) / PPM_01
   Lateral boundary conditions, cyclic
   Turbulence, TKEL 3D (DEAR mixing length)
   Cloud scheme / Convection / Radiation, NONE
   Wind turbine, DTU 10 MW reference turbine (hub height 119 m ; rotor radius 89.15 m)

Declination
-------------
.. csv-table::
   :header: Configuration, Method, Input files
   :widths: 30, 30, 40

   EOLIENNE_FAST/ADNR, ADNR, data_farm.csv ; data_turbine.csv
   EOLIENNE_FAST/ALM, ALM, data_farm.csv ; data_turbine.csv ; data_blade.csv ; data_airfoil.csv

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_prep_ideal, run_prep_ideal_xyz
   002_mesonh, run_mesonh_xyz

Specificities
----------------
**Technical specificities**

- Very small grid and very short run: a few seconds of computation
- Same input file format as the physical cases (wind farm, turbine, blade and airfoil descriptions in CSV files)
- The turbine is coarser than the grid: the results are not physical

Validation
----------------
No figure: the test only checks that the simulation ends normally and that the rotor rotates (outputs of the wind turbine
diagnostics in the listing / output files).

Numerical resources
--------------------
1 core, a few seconds (local case).

References
----------------
- Joulin, P.-A., M. L. Mayol, V. Masson, F. Blondel, Q. Rodier, M. Cathelain, and C. Lac, 2020: The Actuator Line Method in the meteorological LES model Meso-NH to analyze the Horns Rev 1 wind farm photo case. Frontiers in Earth Science, 7, 350.
