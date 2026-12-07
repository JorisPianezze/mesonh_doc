Clouds and aerosols over Corsica (ICCARE_CORSE)
================================================

Case description
----------------
The ICCARE_CORSE case simulates a 30 h period over Corsica and the surrounding Mediterranean Sea, from 13 October 2016 18 UTC to
15 October 2016 00 UTC, with two nested domains at 2 km and 500 m. The model uses the two-moment microphysics LIMA coupled with
prognostic **dust and sea salt aerosols**, the initial and boundary conditions coming from the IFS analyses and from the CAMS
aerosol reanalysis.

The case evaluates aerosol-cloud-precipitation interactions (CCN and IFN from dust and sea salt) in orographic and marine
clouds, at a resolution (500 m) where the 3D turbulence scheme is used. It is one of the most expensive real cases of the
catalogue (five segments of 6 h on 20 nodes).

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/ICCARE_CORSE

        - :dir:`folder` 000_get_external_files : download of the IFS and CAMS files (``script_get_transfert``)
        - :dir:`folder` 001_pgd : PGD of both domains and PREP_NEST_PGD (``run_preps_and_nest.sh``)
        - :dir:`folder` 002_prep : PREP_REAL_CASE of domain 1, SPAWNING and PREP_REAL_CASE of domain 2
        - :dir:`folder` 003_run : five segments of 6 h (``run_mesonh_seg1.sh`` to ``run_mesonh_seg5.sh``) and diagnostics

   The input files can be downloaded from
   http://mesonh.aero.obs-mip.fr/mesonh/dir_doc/dir_namelist_examples/GRIB_KTEST/IFS_CAMS_ICCARE.tar.gz.

Configuration
----------------
.. csv-table::
   :header: Parameter, Domain 1, Domain 2
   :widths: 30, 30, 30

   Grid, Mercator projection centred on 42°N / 9°E, same
   Horizontal grid, 300 x 300 (2 km: 600 km x 600 km), 600 x 800 (500 m ; ratio 4)
   Vertical grid, 70 levels: 40 m at the ground stretched to 400 m, same
   Initial / boundary conditions, IFS analyses every 6 h + CAMS aerosols, domain 1 (two-way nesting)
   Integration length, 5 x 21600 s (30 h), same
   Time step, 12 s (segments 1-3) / 5 s (segments 4-5), 4 s / 1.7 s (NDTRATIO = 3)
   Advection, WENO5 + RK53 / PPM_01, WENO5 + RK53 / PPM_01
   Turbulence, TKEL 1D (BL89), TKEL 3D (BL89)
   Shallow convection, EDKF, NONE
   Cloud scheme, LIMA (2 moments for c r i s g ; no hail), same
   Radiation, ECMW, ECMW
   Aerosols, dust and sea salt (with deposition), same

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   000_get_external_files, script_get_transfert
   001_pgd, run_preps_and_nest.sh
   002_prep, run_prep_real_case_dom1.sh ; run_spawning.sh ; run_prep_real_case_dom2.sh
   003_run, run_mesonh_seg1.sh to run_mesonh_seg5.sh ; run_diag_dom1.sh / run_diag_2dom.sh

Specificities
----------------
**Scientific specificities**

- Orographic and marine clouds and precipitation over a mountainous island
- Prognostic dust and sea salt, used as CCN/IFN by LIMA
- 500 m resolution with 3D turbulence over complex terrain

**Technical specificities**

- Aerosols initialized from CAMS in PREP_REAL_CASE (``CAM1.nam``) and deposition of dust, sea salt and aerosols in both domains (``LDEPOS_*``)
- LIMA with process splitting (``LPTSPLIT=T``)
- Long run in five segments, with a smaller time step for the last two segments

Validation
----------------
No plotting script is provided: the diagnostics (``DIAG``) of both domains can be used to compare the precipitation with the
observations over Corsica.

Numerical resources
--------------------
Values of the SBATCH headers.

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   ICCARE_CORSE, PGD + NEST, 1 core, 10 min
   ICCARE_CORSE, prep_real_case (each domain), 2 nodes / 16 cores, 1 h
   ICCARE_CORSE, mesonh (each segment), 20 nodes / 1920 cores, 12 h (segments 1-3) / 24 h (segments 4-5)
   ICCARE_CORSE, diag, 1 to 8 nodes / 10 to 120 cores, 4 to 6 h

References
----------------
- :cite:t:`vie_lima_2016` (LIMA)
- :cite:t:`grini_dusty_2006` (dust)
