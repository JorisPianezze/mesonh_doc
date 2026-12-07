Chemistry and biogenic emissions over Europe (CHARMEX)
=======================================================

Case description
----------------
The CHARMEX case simulates gaseous chemistry and aerosols over western Europe and the Mediterranean basin on 30 June 2014,
in the framework of the ChArMEx programme (Chemistry-Aerosol Mediterranean Experiment). The model is run with the ReLACS3
chemical mechanism, MACCity anthropogenic emissions, the ORILAM aerosol scheme and chemical initial/boundary conditions from a
global chemistry model (MOZART, ``MOZ1.nam``).

The case has two parts:

- **MEGAN**: four one-hour simulations on a 50 km domain that test the **online biogenic emissions** of volatile organic
  compounds (isoprene, terpenes): no biogenic flux, default parameterization, SOLMON and MEGAN (``CPARAMBVOC``);
- **NO_MEGAN**: a 12 h simulation at 50 km followed by a 12.5 km simulation forced by the 50 km one (successive one-way nesting
  with spawned coupling files), with chemistry and aerosols.

.. warning::

   This case needs a ``make user`` compilation (``VER_USER=RELACS``) with the chemical mechanism ``BASIC.f90`` provided in
   ``CHARMEX/SOURCES`` (see ``integration_cases/tools/set_profile_user.sh``). The emission (MEGAN) and photolysis (TUV) data are
   read from ``$HOME/SAVE``.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/CHARMEX

        - :dir:`folder` MEGAN : 001_prep_pgd1, 004_prep_real1, 005_mesonh_tst1 to 005_mesonh_tst4, 006_plot
        - :dir:`folder` NO_MEGAN : all the steps in one directory (``run_pgd``, ``run_prep_real_case``, ``run_mesonh1``, ``run_spa_real``, ``run_mesonh2``)
        - :dir:`folder` SOURCES : chemical mechanism (user code)

   Each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, MEGAN, NO_MEGAN domain 1, NO_MEGAN domain 2
   :widths: 25, 25, 25, 25

   Horizontal grid, 20 x 20 (50 km: 1000 km), 20 x 20 (50 km), 16 x 16 (12.5 km ; ratio 4)
   Vertical grid, 61 levels: 10 m at the ground stretched to 1000 m, same, same
   Initial / boundary conditions, ECMWF operational + MOZART (30 June 2014 00 UTC), same, spawned from domain 1 every 3 h
   Integration length, 3600 s, 43200 s (12 h), 32400 s (9 h)
   Time step, 60 s, 30 s, 30 s
   Advection, WENO5 + RK53 / PPM_01, same, same
   Turbulence, TKEL 1D (BL89), same, same
   Shallow / deep convection, EDKF / KAFR, same, same
   Cloud scheme, ICE3, ICE3, ICE3
   Radiation, ECMW, ECMW, ECMW
   Chemistry / aerosols, ReLACS3 + ORILAM, same, same

Declination
-------------
.. csv-table::
   :header: Configuration, Biogenic emissions
   :widths: 30, 50

   MEGAN/005_mesonh_tst1, no biogenic flux (``LCH_BIO_FLUX=F``)
   MEGAN/005_mesonh_tst2, biogenic flux with the default parameterization
   MEGAN/005_mesonh_tst3, biogenic flux with SOLMON (``CPARAMBVOC='SOLMON'``)
   MEGAN/005_mesonh_tst4, biogenic flux with MEGAN (``CPARAMBVOC='MEGAN'``)
   NO_MEGAN, chemistry and aerosols on two successive domains (50 km then 12.5 km)

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   MEGAN/001_prep_pgd1 (with MEGAN data), run_pgd.sh
   MEGAN/004_prep_real1, run_prep_real_case.sh
   MEGAN/005_mesonh_tst*, run_mesonh.sh
   MEGAN/006_plot, run_python
   NO_MEGAN, run_pgd ; run_prep_real_case ; run_mesonh1 ; run_spa_real ; run_mesonh2

Specificities
----------------
**Scientific specificities**

- Summer photochemistry over Europe and the Mediterranean
- Biogenic VOC emissions computed online by SURFEX (MEGAN, SOLMON)
- Aerosol formation and transport (ORILAM), convective transport of the scalars

**Technical specificities**

- MEGAN emission factors prepared at the PGD step (``NAM_MEGAN_PGD``)
- Chemical initial and boundary conditions from MOZART (``MOZ1.nam``)
- Offline (one-way) nesting by spawning coupling files every 3 h for the 12.5 km domain

Validation
----------------
The figures (MEGAN) compare the four tests: maps of isoprene (ISOP), lumped biogenic species (BIOL, BIOH), formaldehyde (HCHO)
and NO2, showing the impact of the biogenic emission parameterization.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   MEGAN, PGD / prep_real_case, 1 node / 8 cores / 4 cores, 30 min each
   MEGAN, each test, 1 node / 4 cores, 5 h
   NO_MEGAN, prep_real_case / spa_real, 4 cores / 1 core, 2 h 20 / 2 h 30
   NO_MEGAN, mesonh1 / mesonh2, 1 node / 4 cores, 3 h 20 / 10 h

References
----------------
- :cite:t:`tulet_description_2003`
- :cite:t:`tulet_orilam_2005`
- :cite:t:`crassier_development_2000`
