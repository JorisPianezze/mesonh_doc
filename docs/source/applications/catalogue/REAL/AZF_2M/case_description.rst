AZF plume dispersion (AZF_2M)
==============================

Case description
----------------
The AZF_2M case simulates the atmospheric dispersion of the plume released by the explosion of the AZF chemical plant in
Toulouse (France) on 21 September 2001 (around 08:17 UTC). Two nested domains (2.5 km and 500 m) are initialized and forced by
the ECMWF operational analyses/forecasts, and the release is represented by passive pollutants emitted at the plant location
with the **PASPOL** module (``LPASPOL=T``). An aircraft trajectory, given in a CSV file, samples the model fields along its path
(``NAM_FLYERS``).

The case is the reference real case for passive tracer dispersion (PASPOL) and for aircraft outputs, in a two-way nested
configuration (2M: two models) at a resolution close to that of operational dispersion studies.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/AZF_2M

        - :dir:`folder` 001_pgd1, 002_pgd2, 003_nest : physiographic files of the two domains and orography consistency (PREP_PGD, PREP_NEST_PGD)
        - :dir:`folder` 004_arp2lfi : initial and coupling files of domain 1 from the ECMWF GRIB files (PREP_REAL_CASE)
        - :dir:`folder` 005_spa_mod1_mod2, 006_preal : SPAWNING and PREP_REAL_CASE of domain 2
        - :dir:`folder` 007_run : two-domain run (EXSEG1.nam, EXSEG2.nam, aircraft_data.csv)
        - :dir:`folder` 009_python : plots

   Each job submits the next one. The input GRIB files are read from ``$HOME/SAVE/GRIB_KTEST``.

Configuration
----------------
.. csv-table::
   :header: Parameter, Domain 1, Domain 2
   :widths: 30, 30, 30

   Horizontal grid, 50 x 50 (2.5 km: 125 km x 125 km) centred on Toulouse, 120 x 90 (500 m ; ratio 5)
   Vertical grid, 40 levels (manual grid: 72 m at the ground), same
   Initial / boundary conditions, ECMWF operational (21 Sept 2001 09 UTC ; coupling at 12 UTC), domain 1 (two-way nesting)
   Integration length, 3600 s (1 h from 09 UTC), same
   Time step, 10 s, 2 s
   Advection, CEN4TH + RKC4 / PPM_01, CEN4TH + RKC4 / PPM_01
   Turbulence, TKEL 1D (BL89), TKEL 1D (BL89)
   Shallow convection, EDKF, NONE
   Cloud scheme, ICE3, ICE3
   Radiation, ECRA, ECRA
   Deep convection, NONE, NONE
   Surface, SURFEX, SURFEX
   Tracers, PASPOL passive pollutants, PASPOL passive pollutants

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_pgd1 / 002_pgd2, run_prep_pgd_xyz
   003_nest, run_prep_nest_pgd_xyz
   004_arp2lfi, run_arp2lfi_xyz
   005_spa_mod1_mod2, run_spawning_xyz
   006_preal, run_preal_xyz
   007_run, run_mesonh
   009_python, run_python

Specificities
----------------
**Scientific specificities**

- Transport and dispersion of an accidental release in the boundary layer over Toulouse
- Emission of passive pollutants at given times and locations with PASPOL

**Technical specificities**

- Full real-case chain with two domains (PGD, NEST_PGD, PREP_REAL_CASE, SPAWNING)
- Two-way grid nesting (``NDTRATIO(2)=5``, ``XWAY(2)=2``)
- Aircraft trajectory read from ``aircraft_data.csv`` (``NAM_FLYERS``, ``NAM_AIRCRAFTS``)

Validation
----------------
The figures show the surface sensible and latent heat fluxes, the low-level wind and the concentration of the passive pollutants
released by the plant in both domains, and the time series along the aircraft trajectory.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   AZF_2M, PGD / NEST_PGD, 1 node / 4 cores, 30 min each
   AZF_2M, 004_arp2lfi / spawning, 1 core, 1 h 30 / 30 min
   AZF_2M, 006_preal, 1 node / 8 cores, 1 h 30
   AZF_2M, 007_run, 1 node / 8 cores, 2 h

References
----------------
- :cite:t:`lac_overview_2018`
