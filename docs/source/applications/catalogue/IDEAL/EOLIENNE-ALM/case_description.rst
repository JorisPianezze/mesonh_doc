Wind turbines: actuator line method (EOLIENNE-ALM)
===================================================

Case description
----------------
The EOLIENNE-ALM cases simulate wind turbines represented with the **Actuator Line Method** (Joulin et al., 2020): each blade
is a rotating line of 42 blade elements on which lift and drag forces are computed from the airfoil polars. The method resolves
the blade tip vortices and the unsteady wake, which requires a fine grid (a few metres) and a time step small enough for the
blade tip not to cross more than one cell per time step.

The three configurations explore the resolution and the nested workflow:

- 01_1WT_low_res: one DTU 10 MW turbine in a 5 m domain;
- 02_1WT_high_res: the same turbine in a 2 m domain (2250 x 600 x 168 points, about 2.3 x 10\ :sup:`8` points), the most expensive case
  of the catalogue;
- 03_2WT_and_Nest: two turbines in a 10 m son domain nested in a 50 m father domain, after a precursor run.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/EOLIENNE/ALM

        - :dir:`folder` 01_1WT_low_res : 01_PREP, 02_RUN_EOL
        - :dir:`folder` 02_1WT_high_res : 01_PREP, 02_RUN_EOL (4 segments: ``run_mesonh``, ``run_mesonh_seg2`` to ``run_mesonh_seg4``)
        - :dir:`folder` 03_2WT_and_Nest : 01_PREP, 02_SPAWN, 03_RUN_PRE, 04_RUN_EOL

   Each configuration is launched with ``run_case`` (``run_all`` launches the three). Each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, 01_1WT_low_res, 02_1WT_high_res, 03_2WT_and_Nest
   :widths: 25, 25, 25, 25

   Horizontal grid, 900 x 240 (5 m), 2250 x 600 (2 m), 90 x 40 (50 m) + son 250 x 100 (10 m)
   Vertical grid, 160 levels (constant 5 m), 168 levels (2 m up to 250 m then stretched to 10 m), 80 levels (constant 10 m)
   Time step, 0.05 s, 0.01 s, 5 s / 1 s (precursor) then 1 s / 0.1 s
   Duration, 306.25 s, 306.25 s (100 + 100 + 100 + 6.25 s), 1200 s precursor + 2400 s with turbines
   Number of turbines, 1, 1, 2 (son domain)
   Lateral boundary conditions, cyclic, cyclic, cyclic (father) / open (son)

Common settings: CEN4TH + RKC4 advection for momentum (PPM_01 for scalars), TKEL 3D turbulence with HM21 mixing length,
large-scale forcing (``LFORCING=T``), no microphysics and no radiation, DTU 10 MW turbine (hub height 119 m, rotor radius
89.15 m), ``CSMEAR='3LIN'``, ``CINTERP='8NB'``.

Steps
----------------
.. csv-table::
   :header: Step, Description
   :widths: 30, 50

   01_PREP, PREP_IDEAL_CASE
   02_SPAWN (03 only), SPAWNING of the 10 m son domain
   03_RUN_PRE (03 only), two-domain precursor run without turbine
   02_RUN_EOL / 04_RUN_EOL, run with the turbine(s) and plots (``run_python``)

Specificities
----------------
**Scientific specificities**

- Resolved blade tip vortices and unsteady wake (meandering) behind the rotor
- Sensitivity of the wake to the grid resolution (5 m vs 2 m)
- Wake interaction between two turbines in line (different rotation speeds and pitch)

**Technical specificities**

- ``CMETH_EOL='ALM'`` with ``NAM_EOL_ALM``: farm, turbine, blade and airfoil CSV files, ``NNB_RADELT=42``
- Very small time steps imposed by the blade tip velocity (0.05 s at 5 m, 0.01 s at 2 m)
- Restart in 4 segments for the high-resolution configuration
- Turbines in model 2 only (``NMODEL_EOL=2``) in the nested configuration

Validation
----------------
The figures show the wake in horizontal and vertical cross-sections (``eol_2D_fields.py``) and the aerodynamic variables along
the blades, thrust and power (``eol_aerodyn_var.py``), to be compared between resolutions and with the ADR/ADNR methods.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos, 128 cores per node).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   01_1WT_low_res, 01_PREP / 02_RUN_EOL, 20 cores / 4 nodes - 512 cores, 10 min / 12 h
   02_1WT_high_res, 01_PREP, 2 nodes / 256 cores, 30 min
   02_1WT_high_res, 02_RUN_EOL (4 segments), 32 nodes / 2048 cores, 24 h + 20 h + 20 h + 5 h
   03_2WT_and_Nest, 03_RUN_PRE / 04_RUN_EOL, 2 nodes / 256 cores, 5 h 10 / 3 h

References
----------------
- Joulin, P.-A., M. L. Mayol, V. Masson, F. Blondel, Q. Rodier, M. Cathelain, and C. Lac, 2020: The Actuator Line Method in the meteorological LES model Meso-NH to analyze the Horns Rev 1 wind farm photo case. Frontiers in Earth Science, 7, 350.
