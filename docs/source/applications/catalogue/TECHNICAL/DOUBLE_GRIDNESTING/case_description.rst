Chained two-domain simulations (DOUBLE_GRIDNESTING)
====================================================

Case description
----------------
This technical case checks the chaining of two independent two-domain simulations, the second one being forced by the outputs of
the first one, so that the four domains are nested as dom1 > dom2 > dom3 > dom4:

- **SIMU1**: a classical two-domain simulation (7.5 km and 2.5 km) over the Toulouse area, initialized from the ECMWF analysis
  of 10 August 2003 (2003 heat wave), without coupling file;
- **SIMU2**: a second two-domain simulation (2.5 km and 500 m) whose domain 3 is defined on the grid of domain 2 of SIMU1
  (``IDXRATIO=1``) and whose initial and coupling files are produced by SPAWNING and PREP_REAL_CASE from the outputs of SIMU1.

It is the reference workflow to downscale a Meso-NH simulation with another Meso-NH simulation (offline nesting), for example to
run a high-resolution LES forced by a mesoscale simulation.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/DOUBLE_GRIDNESTING

        - :dir:`folder` SIMU1 : 001_pgd1, 002_pgd2, 003_prep_nest_pgd, 004_prep_real_d1, 005_spawning, 006_prep_real_d2, 007_run
        - :dir:`folder` SIMU2 : 001_pgd3, 002_pgd4, 003_prep_nest_pgd, 004_spawning_d2tod3_INIT, 005_prep_real_d3_INIT, 006_spawning_d2tod3_CPL1, 007_prep_real_d3_CPL1, 008_spawning_d4, 009_prep_real_d4, 010_run

   ``make`` runs SIMU1 then SIMU2 (see ``readme``). There is no plot.

Configuration
----------------
.. csv-table::
   :header: Parameter, SIMU1 (dom1 / dom2), SIMU2 (dom3 / dom4)
   :widths: 30, 30, 30

   Horizontal grid, 27 x 27 (7.5 km) / 30 x 30 (2.5 km ; ratio 3), 20 x 20 (2.5 km ; ratio 1 on dom2) / 25 x 25 (500 m ; ratio 5)
   Vertical grid, 50 levels (20 m at the ground stretched to 700 m), same
   Initial / boundary conditions, ECMWF analysis of 10 August 2003 00 UTC (no coupling file), SIMU1 dom2 outputs (initial file + 1 coupling file)
   Integration length, 3600 s, 3600 s
   Time step, 100 s / 50 s, 60 s / 30 s
   Advection, WENO5 + RK53 / PPM_01, same
   Turbulence, TKEL 1D (BL89), same
   Deep / shallow convection, KAFR (outer domain) / EDKF, same
   Cloud scheme, ICE3, ICE3
   Radiation, ECMW, ECMW

Steps
----------------
.. csv-table::
   :header: Step, Description
   :widths: 30, 50

   SIMU1/001-003, PGD of dom1 and dom2 and PREP_NEST_PGD
   SIMU1/004-006, PREP_REAL_CASE of dom1 (GRIB) ; SPAWNING and PREP_REAL_CASE of dom2
   SIMU1/007_run, two-domain run
   SIMU2/001-003, PGD of dom3 (from PGD2) and dom4 and PREP_NEST_PGD
   SIMU2/004-007, initial file (INIT) and coupling file (CPL1) of dom3 from SIMU1 dom2 outputs (SPAWNING + PREP_REAL_CASE)
   SIMU2/008-009, SPAWNING and PREP_REAL_CASE of dom4 from the initial file of dom3
   SIMU2/010_run, two-domain run forced by SIMU1

Specificities
----------------
**Technical specificities**

- The first PGD of SIMU2 (PGD3) must be defined with respect to the second PGD of SIMU1 (PGD2)
- The SPAWNING + PREP_REAL_CASE pair must be repeated for each coupling file wanted for dom3
- Initial and coupling files produced from Meso-NH outputs (``HATMFILETYPE='MESONH'``)

Validation
----------------
No figure: the case checks that the whole chain runs and that the second simulation is correctly forced by the first one.

Numerical resources
--------------------
1 to a few cores, a few minutes (local case).

References
----------------
- :cite:t:`lac_overview_2018`
