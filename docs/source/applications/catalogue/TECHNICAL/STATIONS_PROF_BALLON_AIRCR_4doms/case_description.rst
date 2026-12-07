Stations, profilers, balloons and aircraft on 4 domains (STATIONS_PROF_BALLON_AIRCR_4doms)
===========================================================================================

Case description
----------------
This technical case tests the **point and moving outputs** of Meso-NH (stations, profilers, probes, balloons and aircraft) in a
configuration with four two-way nested domains (10 km, 5 km, 2.5 km and 1.25 km) on the 16 January 1998 situation (ARPEGE analysis
at 06 UTC). The difficulty is technical: the moving objects (balloons, aircraft) travel from one domain to another and from one
MPI process to another, and their outputs must be continuous and identical whatever the parallel decomposition, including
across a restart.

The run lasts 600 s, followed by a restart of 300 s (014_run2) to check that the flyers are correctly restarted.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/STATIONS_PROF_BALLON_AIRCR_4doms

        - :dir:`folder` 001_pgd1 to 004_pgd4, 005_nest : physiographic files of the 4 domains
        - :dir:`folder` 006_preal1 : initial file of domain 1 from the ARPEGE analysis
        - :dir:`folder` 007_spa_mod1_mod2 to 012_preal4 : SPAWNING and PREP_REAL_CASE of domains 2, 3 and 4
        - :dir:`folder` 013_run : 4-domain run with stations, profilers, probes, balloons and aircraft (``run_mesonh_xyz``, or ``run_mesonh_xyz_mppdb`` for the parallel debugging tool)
        - :dir:`folder` 014_run2 : restart

   The different steps must be performed in the order indicated by the directory numbers (or with ``make``). There is no plot.

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Technical case
   Domains, 4 nested domains: 30 x 30 (10 km) ; 20 x 20 (5 km) ; 20 x 20 (2.5 km) ; 20 x 20 (1.25 km)
   Vertical grid, 50 levels (60 m at the ground stretched to 700 m)
   Initial state, ARPEGE analysis of 16 January 1998 06 UTC (no coupling file)
   Integration length, 600 s + restart of 300 s
   Time step, 10 s / 5 s / 2.5 s / 1.25 s (NDTRATIO = 2)
   Advection, CEN4TH + leapfrog / PPM_01
   Turbulence, TKEL 1D (BL89)
   Deep / shallow convection, KAFR / KAFR (domain 1) ; KAFR / NONE (domains 2-4)
   Cloud scheme, KESS
   Radiation, ECMW
   Outputs, stations ; profilers ; probes (CSV lists) ; 2 constant-volume balloons ; 2 aircraft (trajectories in ``dimo19a.csv`` and ``dimo19b.csv``)

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_pgd1 to 004_pgd4, run_prep_pgd_xyz
   005_nest, run_prep_nest_pgd_xyz
   006_preal1, run_arp2lfi_xyz
   007 / 009 / 011 (spawning), run_spawning_xyz
   008 / 010 / 012 (prep_real), run_preal_xyz
   013_run, run_mesonh_xyz (or run_mesonh_xyz_mppdb)
   014_run2, run_mesonh_xyz

Specificities
----------------
**Technical specificities**

- Four two-way nested domains prepared by successive SPAWNING / PREP_REAL_CASE
- Fixed outputs: stations, profilers and probes read from CSV files (``probes.csv``, ``profilers.csv``)
- Moving outputs: constant-volume balloons (``CTYPE='CVBALL'``) and aircraft following prescribed trajectories, crossing domains and MPI sub-domains
- Restart of the flyers (014_run2) and optional parallel debugging with MPPDB (``mppdb.nam``)

Validation
----------------
No figure: the case checks that the outputs of the stations, profilers, balloons and aircraft are produced, continuous across
domains and restarts, and independent of the number of MPI processes (non-regression comparison with the reference outputs).

Numerical resources
--------------------
1 to a few cores, a few minutes (local case).

References
----------------
- :cite:t:`lac_overview_2018`
