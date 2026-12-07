High Altitude Ice Crystals over French Guiana (HAIC)
=====================================================

Case description
----------------
The HAIC case simulates tropical deep convection over French Guiana and the Atlantic on 29 May 2015, during the HAIC/HIWC field
campaign (High Altitude Ice Crystals / High Ice Water Content) based in Cayenne. The campaign documented, with in-situ aircraft
measurements, the high concentrations of small ice crystals in the anvils of tropical mesoscale convective systems, which are a
hazard for aircraft engines.

The case is used to evaluate the representation of the ice phase in the anvils (ice water content, ice crystal number) by the
microphysics schemes: ICE3, LIMA with one- or two-moment ice, and the new snow parameterization (``LSNOW_T``). The microphysical
process budgets are computed over masked regions (convective / stratiform / anvil) with the ``MASK`` budgets. A companion
configuration, **HAIC_LIMADUST**, tests LIMA with aerosols initialized from CAMS and Saharan dust acting as ice nuclei.

.. warning::

   HAIC needs a ``make user`` compilation (``VER_USER=HAIC``) with the routine ``set_mask.f90`` provided in ``HAIC/SOURCES``
   (definition of the budget masks).

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/HAIC

        - :dir:`folder` 01_prep_pgd : physiographic file (``run_pgd``)
        - :dir:`folder` 02_prep_real : initial and coupling files from AROME (``run_prep``)
        - :dir:`folder` 03_ICE3, 03_ICE3_SNOWT, 03_LIMA, 03_LIMA_222222, 03_LIMA_Ice1m, 03_LIMA_ICE1M_SNOWT : runs (``run_mesonh``, all launched by ``run_all_mesonh``)
        - :dir:`folder` PYTHON : budget plots
        - :dir:`folder` SOURCES : user routine

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/HAIC_LIMADUST

        - :dir:`folder` 001_pgd, 002_prep_real, 003_mesonh

   Each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, HAIC, HAIC_LIMADUST
   :widths: 30, 30, 30

   Grid, Mercator projection centred on 4.5°N / 51°W, projection centred on 4.5°N / 53.5°W
   Horizontal grid, 360 x 250 points (2.5 km: 900 km x 625 km), 256 x 256 points (4 km: 1024 km x 1024 km)
   Vertical grid, 70 levels: 30 m at the ground to 700 m, 70 levels: 20 m at the ground to 800 m
   Initial / boundary conditions, AROME forecast of 29 May 2015 00 UTC (every 3 h), ECMWF analysis of 16 May 2015 18 UTC + CAMS aerosols
   Integration length, 86400 s (24 h), 64800 s (18 h)
   Time step, 10 s, 3 s
   Advection, CEN4TH + RKC4 / PPM_01, CEN4TH + RKC4 / PPM_01
   Turbulence, TKEL 1D (BL89), TKEL 1D (BL89)
   Shallow convection, EDKF, EDKF
   Cloud scheme, ICE3 or LIMA, LIMA (3 CCN modes ; 4 IFN modes)
   Radiation, ECMW, ECRA with aerosols
   Aerosols, -, dust (``LDUST=T``) and CAMS aerosols

Declination
-------------
.. csv-table::
   :header: Configuration, Cloud scheme, Description
   :widths: 25, 15, 60

   HAIC/03_ICE3, ICE3, ICE3 (``LRED=T``)
   HAIC/03_ICE3_SNOWT, ICE3, ICE3 with the new snow parameterization (``LSNOW_T=T``)
   HAIC/03_LIMA, LIMA, LIMA with default settings and process splitting
   HAIC/03_LIMA_222222, LIMA, two moments for all the species (c r i s g h)
   HAIC/03_LIMA_Ice1m, LIMA, LIMA with one-moment ice (explicit CCN activation settings)
   HAIC/03_LIMA_ICE1M_SNOWT, LIMA, two moments for c r ; one moment for i s g h ; ``LSNOW_T=T``
   HAIC_LIMADUST, LIMA, LIMA coupled with dust and CAMS aerosols (CCN / IFN) and ecRad

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   01_prep_pgd, run_pgd
   02_prep_real, run_prep
   03_*, run_mesonh (launched by run_all_mesonh)
   PYTHON, run_python

Specificities
----------------
**Scientific specificities**

- Tropical mesoscale convective systems with extended anvils
- High ice water content and small ice crystals in the anvils; secondary ice production
- Aerosol-cloud interactions with dust as ice nuclei (HAIC_LIMADUST)

**Technical specificities**

- Process budgets of the microphysics over 3 masks (``CBUTYPE='MASK'``, user routine ``set_mask.f90``)
- Same initial state for all the microphysics variants
- AROME forecast used as initial and coupling files (``CFILE`` for the surface)

Validation
----------------
The figures show, for each variant and each mask, the budgets of all the microphysical processes (nucleation, deposition,
aggregation, riming, melting, sedimentation, secondary ice production...) for the mixing ratios and the number concentrations,
to be compared between the schemes and with the ice water contents measured during the campaign.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   HAIC, 02_prep_real, 1 node / 16 cores, 1 h
   HAIC (each variant), mesonh, 8 nodes / 1024 cores, 5 h
   HAIC_LIMADUST, mesonh, 8 nodes / 1024 cores, 5 h

References
----------------
- :cite:t:`vie_lima_2016` (LIMA)
- :cite:t:`pinty_mixed-phase_1998` (ICE3)
