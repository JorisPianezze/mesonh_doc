Aerosols and chemistry over Réunion Island (BIOMAIDO)
======================================================

Case description
----------------
The BIOMAIDO case simulates the atmospheric composition over Réunion Island (Indian Ocean) during the BIO-MAÏDO field campaign
(March-April 2019, Maïdo observatory), starting on 28 March 2019 at 06 UTC. Two nested domains (8 km and 2 km) are run with the
**full chemistry-aerosol-cloud coupling** of Meso-NH: gaseous chemistry (ReLACS mechanism, MACCity anthropogenic emissions),
lognormal aerosols ORILAM, sea salt with their emission, oceanic emission of dimethyl sulfide (DMS) and the two-moment
microphysics LIMA, initialized with chemical and aerosol fields from CAMS.

It is the reference real case for the coupling between marine biogenic emissions (DMS and its oxidation into sulfate),
sea salt, aerosol-cloud interactions with LIMA and orographic clouds.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/BIOMAIDO_DMS

        - :dir:`folder` 001_prep_pgd1, 002_prep_pgd2, 003_prep_nest : physiographic files
        - :dir:`folder` 004_prep_real_case_d1 : initial and coupling files of domain 1 (ECMWF + CAMS: CAM1.nam)
        - :dir:`folder` 005_prep_real_case_d2 : SPAWNING and PREP_REAL_CASE of domain 2
        - :dir:`folder` 006_mesonh_283TO3003 : two-domain run (ReLACS / MACCity namelists)
        - :dir:`folder` PYTHON : plots

   Each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, Domain 1, Domain 2
   :widths: 30, 30, 30

   Horizontal grid, 60 x 60 (8 km: 480 km x 480 km), 60 x 60 (2 km ; ratio 4)
   Vertical grid, 45 levels: 60 m at the ground stretched to 1000 m, same
   Initial / boundary conditions, ECMWF operational + CAMS (28 March 2019 06 UTC ; coupling at 12 UTC), domain 1 (two-way)
   Integration length, 21600 s (6 h), same
   Time step, 30 s, 6 s
   Advection, WENO5 + RK53 / PPM_01, WENO5 + RK53 / PPM_01
   Turbulence, TKEL 1D (BL89), TKEL 1D (BL89)
   Shallow convection, EDKF, EDKF
   Cloud scheme, LIMA, LIMA
   Radiation, ECMW, ECMW
   Deep convection, NONE, NONE
   Chemistry / aerosols, ReLACS + ORILAM + sea salt + DMS, same

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_prep_pgd1 / 002_prep_pgd2, run_pgd.sh
   003_prep_nest, run_prep_nest.sh
   004_prep_real_case_d1, run_prep_real_case.sh
   005_prep_real_case_d2, run_prep_real_case.sh (SPAWNING + PREP_REAL_CASE)
   006_mesonh_283TO3003, run_mesonh.sh
   PYTHON, run_python

Specificities
----------------
**Scientific specificities**

- Marine boundary layer of the tropical Indian Ocean and orographic clouds of Réunion
- Oceanic DMS emission and oxidation, sulfate formation, sea salt emission
- Aerosol-cloud interactions with LIMA (CCN activation from the aerosol population)

**Technical specificities**

- Chemistry (``LUSECHEM=T``), ORILAM (``LORILAM=T``) and sea salt (``LSALT=T``) initialized in PREP_REAL_CASE from CAMS (``CAM1.nam``)
- ReLACS chemical mechanism with MACCity emissions (``ReLACS_MACCity_*.nam``)
- Two-way nesting (``NDTRATIO(2)=5``) on 64 cores

Validation
----------------
The figures show maps and cross-sections of the chemical species (DMS, SO2, sulfuric acid, NO2, HCHO, PAN, CH4...), of the
sea salt modes (SLTM01 to SLTM08) and of the aerosol deposition, to check the emissions and the chemical evolution in the
two domains.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   BIOMAIDO_DMS, PGD, 1 node / 8 cores, 30 min each
   BIOMAIDO_DMS, prep_real_case d1 / d2, 1 core, 1 h 30 / 30 min
   BIOMAIDO_DMS, mesonh, 1 node / 64 cores, 4 h 30

References
----------------
- :cite:t:`tulet_orilam_2005` (ORILAM)
- :cite:t:`vie_lima_2016` (LIMA)
- :cite:t:`leriche_cloud_2013`
