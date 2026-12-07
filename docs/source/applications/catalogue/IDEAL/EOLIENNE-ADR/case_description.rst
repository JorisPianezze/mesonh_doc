Wind turbine: rotating actuator disk (EOLIENNE-ADR)
====================================================

Case description
----------------
The EOLIENNE-ADR case simulates a single wind turbine represented with the **Actuator Disk Rotating** method: the rotor disk is
divided into blade elements (36 radial x 112 azimuthal elements) on which lift and drag forces are computed from the blade
geometry (chord, twist) and the airfoil polars, using the local relative wind. Contrary to ADNR, the method gives the
distribution of the forces on the rotor, the power and the rotation of the wake, at a cost much lower than the ALM because it
does not need to resolve the blade motion in time.

The configuration (``01_1WT_opti``) is a 10 m LES of the DTU 10 MW reference turbine (rotor diameter 178 m) and is used as a
reference for the optimization of the ADR code (computation time of the wind turbine routines).

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/EOLIENNE/ADR/01_1WT_opti

        - :dir:`folder` 01_PREP : PREP_IDEAL_CASE (``run_prep``)
        - :dir:`folder` 02_RUN_EOL : run with the turbine (``run_mesonh``), post-processing (``run_postprocess``) and plots (``run_python``)

   The case is launched with ``run_case``; each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Idealized (applicative) case
   Horizontal grid, 450 x 120 points (10 m: 4.5 km x 1.2 km)
   Vertical grid, 80 levels with constant 10 m spacing
   Initial state, sounding (``CIDEAL='RSOU'``) with large-scale forcing (``LFORCING=T``)
   Integration length, 306 s
   Time step, 1 s
   Advection, CEN4TH + RKC4 (momentum) / PPM_01
   Lateral boundary conditions, cyclic
   Turbulence, TKEL 3D (HM21 mixing length)
   Cloud scheme / Convection / Radiation, NONE
   Wind turbine, DTU 10 MW (hub height 119 m ; rotor radius 89.15 m ; rotation speed 0.84 rad/s)

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   01_PREP, run_prep
   02_RUN_EOL, run_mesonh ; run_postprocess ; run_python

Specificities
----------------
**Scientific specificities**

- Forces on the rotor from blade element theory (lift and drag from airfoil polars)
- Wake deficit and wake rotation behind the turbine

**Technical specificities**

- ``CMETH_EOL='ADR'`` with ``NAM_EOL_ADR``: farm, turbine, blade and airfoil CSV files, ``NNB_RADELT=36``, ``NNB_AZIELT=112``, interpolation ``CINTERP='CLS'``
- Short run (306 s) on 256 cores used as a timing reference

Validation
----------------
The figures show the wake in horizontal and vertical cross-sections (``eol_2D_fields.py``) and the aerodynamic variables along
the blade elements, thrust and power (``eol_aerodyn_var.py``).

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos, 128 cores per node).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   ADR/01_1WT_opti, 01_PREP, 1 node / 20 cores, 10 min
   ADR/01_1WT_opti, 02_RUN_EOL, 2 nodes / 256 cores, 30 min
   ADR/01_1WT_opti, plots, 1 core, up to 3 h

References
----------------
- Joulin, P.-A., M. L. Mayol, V. Masson, F. Blondel, Q. Rodier, M. Cathelain, and C. Lac, 2020: The Actuator Line Method in the meteorological LES model Meso-NH to analyze the Horns Rev 1 wind farm photo case. Frontiers in Earth Science, 7, 350.
