Wind turbines: actuator disk (EOLIENNE-ADNR)
=============================================

Case description
----------------
The EOLIENNE-ADNR cases simulate the wake of wind turbines represented with the **Actuator Disk Non-Rotating** method: the rotor
is a disk applying a thrust force computed from a thrust coefficient (``Ct_inf`` in ``data_farm.csv``) and the wind at the disk.
It is the cheapest wind turbine model of Meso-NH, suitable for wind farms at 10 m resolution.

The three configurations follow the typical workflow of a wind farm study, from a single turbine to two turbines in a nested
domain whose inflow turbulence is produced by a precursor simulation:

- 01-1WT: one turbine in a single 10 m domain;
- 02-1WT_and_Nest: a 50 m father domain and a 10 m son domain; a precursor run without turbine develops the turbulence, then the
  turbine is activated in the son domain (restart);
- 03-2WT_Pre_and_Nest: same with two turbines in line, the father domain being spun up alone before the spawning.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/EOLIENNE/ADNR

        - :dir:`folder` 01-1WT : 01_PREP, 02_RUN_EOL
        - :dir:`folder` 02-1WT_and_Nest : 01_PREP, 02_SPAWN, 03_RUN_PRE, 04_RUN_EOL
        - :dir:`folder` 03-2WT_Pre_and_Nest : 01_PREP, 02_RUN_PERE, 03_SPAWN, 04_RUN_PRE, 05_RUN_EOL

   Each configuration is launched with ``run_case`` (``run_all`` launches the three). Each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, 01-1WT, 02-1WT_and_Nest, 03-2WT_Pre_and_Nest
   :widths: 25, 25, 25, 25

   Grid (father), 450 x 120 x 80 (10 m), 90 x 40 x 80 (50 m), 90 x 40 x 80 (50 m)
   Grid (son), -, 250 x 100 (10 m ; ratio 5), 250 x 100 (10 m ; ratio 5)
   Vertical grid, constant 10 m, constant 10 m, constant 10 m
   Time step, 1 s, 5 s / 1 s, 5 s / 1 s (4 s / 1 s with turbines)
   Duration, 3600 s, 1200 s precursor + 2400 s with turbine, 1200 s father alone + 1200 s precursor + 1200 s with turbines
   Number of turbines, 1, 1 (son), 2 (son)
   Lateral boundary conditions, cyclic, cyclic (father) / open (son), cyclic (father) / open (son)
   Turbulence, TKEL 3D (HM21), TKEL 3D (HM21), TKEL 3D (HM21)

Common settings: CEN4TH + RKC4 advection for momentum (PPM_01 for scalars), Durran equations, large-scale forcing
(``LFORCING=T``), no microphysics, no radiation, DTU 10 MW turbine (hub height 119 m, rotor radius 89.15 m), force smeared on
the grid with ``CSMEAR='3LIN'``.

Steps
----------------
.. csv-table::
   :header: Step, Description
   :widths: 30, 50

   01_PREP, PREP_IDEAL_CASE of the (father) domain
   02_RUN_PERE (03 only), spin-up of the father domain alone
   02_SPAWN / 03_SPAWN, SPAWNING of the 10 m son domain
   03_RUN_PRE / 04_RUN_PRE, two-domain precursor run without turbine
   02_RUN_EOL / 04_RUN_EOL / 05_RUN_EOL, run with the turbine(s) (restart in the nested configurations) and plots (``run_python``)

Specificities
----------------
**Scientific specificities**

- Wake deficit and wake recovery behind one or two turbines in a turbulent boundary layer
- Interaction of two turbines in line (second one in the wake of the first one: ``Ct_inf`` 0.82 and 0.95)

**Technical specificities**

- ``CMETH_EOL='ADNR'`` with ``NAM_EOL_ADNR`` (``CFARM_CSVDATA``, ``CTURBINE_CSVDATA``, interpolation ``CINTERP='8NB'``)
- Turbines activated in model 2 only (``NMODEL_EOL=2``) in the nested configurations
- Precursor/restart workflow to start the turbine in a developed turbulent flow

Validation
----------------
The figures (``eol_2D_fields.py``) show horizontal and vertical cross-sections of the wind through the rotor(s) at hub height,
displaying the wake deficit and its recovery downstream.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos, 128 cores per node).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   all, 01_PREP, 1 node / 10 cores, 10 min
   01-1WT, 02_RUN_EOL, 2 nodes / 256 cores, 1 h
   02-1WT_and_Nest, 03_RUN_PRE / 04_RUN_EOL, 2 nodes / 256 cores, 5 h 10 / 4 h
   03-2WT_Pre_and_Nest, 02_RUN_PERE / 04_RUN_PRE / 05_RUN_EOL, 2 nodes / 256 cores, 5 h 10 each

References
----------------
- Joulin, P.-A., M. L. Mayol, V. Masson, F. Blondel, Q. Rodier, M. Cathelain, and C. Lac, 2020: The Actuator Line Method in the meteorological LES model Meso-NH to analyze the Horns Rev 1 wind farm photo case. Frontiers in Earth Science, 7, 350.
