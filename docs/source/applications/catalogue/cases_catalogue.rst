.. _cases_catalogue:

Namelist catalogue
============================================

This catalogue describes the integration cases available in :dir:`folder` /examples/integration_cases.
The tables below summarize the grids, the dynamics and the physics of
the cases so that they can be compared; each case (or group of cases) has a technical sheet giving its scientific purpose, the
steps to launch it, its specificities, its validation, the numerical resources and references.

.. note::

   - Cases in ``integration_cases/local`` run on a workstation (single node, from minutes to an hour)
   - Cases in ``integration_cases/hpc`` need a cluster. Their SBATCH headers are set for Météo-France's HPC Belenos
   - All scripts expect the environment of a build: ``. conf/profile_mesonh-$XYZ`` first.
   - Some cases need user routines compiled with ``make user`` (``VER_USER``): COPT81, FIRE_1D, GABLS1, IBM, SUPERCELL, STERAO,
     HAIC and CHARMEX (RELACS). ``integration_cases/tools/set_profile_user.sh`` creates the corresponding profiles.
   - The input files of the real cases (GRIB files, emission data...) are not in the repository. The scripts read them from
     ``$HOME/SAVE/GRIB_KTEST``; they are also available at
     http://mesonh.aero.obs-mip.fr/mesonh/dir_doc/dir_namelist_examples/GRIB_KTEST/.
   - The historical KTEST pack (``examples/test_cases``) and the tutorials (``examples/tutorials``) are not described here.


Idealized cases
---------------------
Idealized cases are single column, 2D or 3D simulations initialized with horizontally uniform vertical profiles (sounding or
constant profiles) by PREP_IDEAL_CASE.

Boundary-layer cases
*************************

.. toctree::
   :maxdepth: 1

   IDEAL/IHOP/case_description.rst
   IDEAL/FIRE/case_description.rst
   IDEAL/GABLS1/case_description.rst
   IDEAL/ARMCU/case_description.rst
   IDEAL/BOMEX/case_description.rst

.. tab-set::

   .. tab-item:: Grids

      .. list-table::
         :header-rows: 1
         :widths: 20 20 20 20 20

         * - Name
           - Dim.
           - Nb pts
           - Dx
           - Dz

         * - IHOP_1D
           - 1D
           - 1x1x100
           - 100m
           - 40m

         * - IHOP_3D
           - 3D
           - 256x256x90
           - 50m
           - 10m

         * - FIRE_1D
           - 1D
           - 1x1x120
           - 2500m
           - 10m

         * - FIRE_3D
           - 3D
           - 50x50x120
           - 50m
           - 10m

         * - GABLS1_1D
           - 1D
           - 1x1x155
           - 2m
           - 2m

         * - GABLS1_3D
           - 3D
           - 100x100x155
           - 2m
           - 2m

         * - ARMCU_1D
           - 1D
           - 1x1x100
           - 40km
           - 40m

         * - ARMCU_3D (DEAR)
           - 3D
           - 64x64x100
           - 100m
           - 40m

         * - ARMCU_3D (HM21)
           - 3D
           - 64x64x100
           - 500m
           - 40m

         * - BOMEX
           - 1D
           - 1x1x75
           - 40km
           - 40m

   .. tab-item:: Dynamics

      .. list-table::
         :header-rows: 1
         :widths: 20 20 20 20 20

         * - Name
           - Wind Advection
           - Dt
           - LBC
           - Duration

         * - IHOP_1D
           - – (1D)
           - 10s
           - CYCL
           - 7h

         * - IHOP_3D
           - CEN4TH
           - 1s
           - CYCL
           - 14h

         * - FIRE_1D
           - – (1D)
           - 120s
           - CYCL
           - 25h

         * - FIRE_3D
           - CEN4TH / WENO5
           - 1s / 5s
           - CYCL
           - 25h

         * - GABLS1_1D
           - – (1D)
           - 10s
           - CYCL
           - 9h

         * - GABLS1_3D
           - CEN4TH
           - 0.2s
           - CYCL
           - 9h

         * - ARMCU_1D
           - – (1D)
           - 100s
           - CYCL
           - 15h

         * - ARMCU_3D (DEAR, HM21)
           - CEN4TH
           - 2s
           - CYCL
           - 12h

         * - BOMEX
           - – (1D)
           - 120s
           - CYCL
           - 8h

   .. tab-item:: Physics

      .. list-table::
         :header-rows: 1
         :widths: 20 20 20 20 20 20 20

         * - Name
           - Surface
           - Rad.
           - Turb.
           - Shallow conv.
           - Micro.
           - Deep conv.

         * - IHOP_1D
           - ideal flux
           - NONE
           - 1D-BL89/RM17
           - EDKF
           - REVE
           - NONE

         * - IHOP_3D
           - ideal flux
           - NONE
           - 3D-DEAR
           - NONE
           - NONE
           - NONE

         * - FIRE_1D
           - SEAFLX (SST)
           - ECMW / ECRA
           - 1D-BL89
           - EDKF
           - KHKO / LIMA
           - NONE

         * - FIRE_3D
           - SEAFLX (SST)
           - ECMW / ECRA
           - 3D-DEAR
           - NONE
           - KHKO / LIMA
           - NONE

         * - GABLS1_1D
           - ideal TSZ0
           - NONE
           - 1D-BL89/RM17
           - NONE
           - NONE
           - NONE

         * - GABLS1_3D
           - ideal TSZ0
           - NONE
           - 3D-DEAR
           - NONE
           - NONE
           - NONE

         * - ARMCU_1D
           - ideal flux
           - NONE
           - 1D-BL89
           - EDKF
           - ICE3
           - NONE

         * - ARMCU_3D
           - ideal flux
           - NONE
           - 3D-DEAR / 3D-HM21
           - NONE
           - ICE3
           - NONE

         * - BOMEX
           - ideal flux
           - NONE
           - 1D-BL89
           - EDKF
           - ICE3
           - NONE


Academic cases
*************************
.. toctree::
   :maxdepth: 1

   IDEAL/2Drelief/case_description.rst
   IDEAL/3Drelief/case_description.rst
   IDEAL/HYDRO/case_description.rst
   IDEAL/COLD_BUBBLE/case_description.rst

.. tab-set::

   .. tab-item:: Grids

      .. list-table::
         :header-rows: 1
         :widths: 20 20 20 20 20

         * - Name
           - Dim.
           - Nb pts
           - Dx
           - Dz

         * - 2Drelief
           - 2D
           - 256x1x48
           - 5000m
           - 40m

         * - 3Drelief
           - 3D
           - 128x96x72
           - 2000m
           - 250m

         * - HYDRO
           - 2D
           - 90x1x121
           - 2000m
           - 250m

         * - COLD_BUBBLE
           - 2D
           - 1024x1x128
           - 50m
           - 50m

   .. tab-item:: Dynamics

      .. list-table::
         :header-rows: 1
         :widths: 20 20 20 20 20 20

         * - Name
           - Wind Advection
           - Equations
           - Dt
           - LBC
           - Duration

         * - 2Drelief
           - CEN4TH
           - DUR
           - 60s
           - OPEN (x) / CYCL (y)
           - 3h

         * - 3Drelief
           - CEN4TH
           - LHE + Boussinesq
           - 80s
           - OPEN
           - 10000s

         * - HYDRO
           - CEN4TH
           - DUR
           - 10s
           - CYCL
           - 15000s

         * - COLD_BUBBLE
           - CEN4TH
           - DUR
           - 0.5s
           - CYCL
           - 900s

   .. tab-item:: Physics

      .. list-table::
         :header-rows: 1
         :widths: 20 20 20 20 20 20

         * - Name
           - Surface
           - Rad.
           - Turb.
           - Micro.
           - Convection

         * - 2Drelief
           - None
           - None
           - 3D-DELT
           - None
           - None

         * - 3Drelief
           - None
           - None
           - None
           - None
           - None

         * - HYDRO
           - None
           - None
           - None
           - None
           - None

         * - COLD_BUBBLE
           - None
           - None
           - None
           - None
           - None

Applicative cases
*************************
.. toctree::
   :maxdepth: 1

   IDEAL/COPT81/case_description.rst
   IDEAL/SUPERCELL/case_description.rst
   IDEAL/STERAO/case_description.rst
   IDEAL/KW78_ELEC/case_description.rst
   IDEAL/LIMA_2D/case_description.rst
   IDEAL/FOG_1D/case_description.rst
   IDEAL/Reunion/case_description.rst
   IDEAL/BLAZE/case_description.rst
   IDEAL/SNOW_BLOW/case_description.rst
   IDEAL/OCEAN_LES/case_description.rst
   IDEAL/IBM-CUBE/case_description.rst
   IDEAL/IBM-CYLINDER/case_description.rst
   IDEAL/IBM-ICIF_OBJ/case_description.rst
   IDEAL/IBM-MUST/case_description.rst
   IDEAL/RECYCLING/case_description.rst
   IDEAL/EOLIENNE/case_description.rst
   IDEAL/EOLIENNE-ADNR/case_description.rst
   IDEAL/EOLIENNE-ADR/case_description.rst
   IDEAL/EOLIENNE-ALM/case_description.rst

.. tab-set::

   .. tab-item:: Grids

      .. list-table::
         :header-rows: 1
         :widths: 20 20 20 20 20

         * - Name
           - Dim.
           - Nb pts
           - Dx
           - Dz

         * - COPT81
           - 2D
           - 320x1x46
           - 1250m
           - 72m

         * - SUPERCELL
           - 3D
           - 600x600x89
           - 500m
           - 10.9m

         * - STERAO
           - 3D
           - 160x160x50
           - 1000m
           - 77m

         * - KW78_ELEC
           - 3D
           - 40x40x30
           - 1000m
           - 500m

         * - LIMA_2D
           - 2D
           - 180x1x50
           - 5000m
           - 60m

         * - FOG_1D
           - 1D
           - 1x1x40
           - -
           - 30m

         * - Reunion
           - 3D
           - 72x80x50
           - 1500m
           - 50m

         * - BLAZE (local)
           - 3D
           - 100x50x30
           - 25m
           - 10m

         * - BLAZE_OROG
           - 3D
           - 200x30x80
           - 25m
           - 10m

         * - BLOWSNOW_c1b1D
           - 1D
           - 1x1x70
           - -
           - 6m

         * - SNOW_BLOW
           - 3D
           - 60x60x70
           - 50m
           - 10m

         * - OCEAN_LES
           - 3D
           - 128x128x100
           - 125m
           - 20m

         * -
           - 3D
           - 320x240x100
           - 12.5m
           - 20m

         * - IBM/CUBE_FLUME_4
           - 3D
           - 640x160x41
           - 3.12cm
           - 3.12cm

         * - IBM/CYLINDER
           - 3D
           - 600x400x10
           - 10m
           - 10m

         * - IBM/ICIF_OBJ
           - 3D
           - 1200x1200x150
           - 1m
           - 1m

         * - IBM/MUST
           - 3D
           - 1200x1200x40
           - 0.6m
           - 0.3m

         * -
           - 3D
           - 600x600x40
           - 0.3m
           - 0.3m

         * - RECYCLING
           - 3D
           - 200x200x125
           - 96m
           - 0.3m

         * -
           - 3D
           - 320x320x125
           - 24m
           - 0.3m

         * - EOLIENNE_FAST (ADNR, ALM)
           - 3D
           - 10x10x10
           - 100m
           - 100m

         * - EOL/ADNR/01-1WT
           - 3D
           - 450x120x80
           - 10m
           - 10m

         * - EOL/ADNR/02-1WT, 03-2WT
           - 3D
           - 90x40x80
           - 50m
           - 10m

         * -
           - 3D
           - 250x100x80
           - 10m
           - 10m

         * - EOL/ADR/01_1WT_opti
           - 3D
           - 450x120x80
           - 10m
           - 10m

         * - EOL/ALM/01_1WT_low_res
           - 3D
           - 900x240x160
           - 5m
           - 5m

         * - EOL/ALM/02_1WT_high_res
           - 3D
           - 2250x600x168
           - 2m
           - 2m

         * - EOL/ALM/03_2WT_and_Nest
           - 3D
           - 90x40x80
           - 50m
           - 10m

         * -
           - 3D
           - 250x100x80
           - 10m
           - 10m

   .. tab-item:: Dynamics

      .. list-table::
         :header-rows: 1
         :widths: 20 20 20 20 20

         * - Name
           - Wind Advection
           - Dt
           - LBC
           - Duration

         * - COPT81
           - CEN4TH
           - 10s / 5s
           - OPEN (x)
           - 8h

         * - SUPERCELL
           - CEN4TH
           - 2s (1s)
           - OPEN
           - 3h

         * - STERAO
           - CEN4TH
           - 2.5s
           - OPEN
           - 3h

         * - KW78_ELEC
           - WENO5
           - 2.5s
           - OPEN
           - 1h

         * - LIMA_2D
           - CEN4TH
           - 10s
           - OPEN (x)
           - 1h

         * - FOG_1D
           - CEN4TH
           - 3s
           - CYCL
           - 18h

         * - Reunion
           - CEN4TH
           - 5s
           - OPEN
           - 1200s

         * - BLAZE (local)
           - WENO3
           - 1s / 2s
           - OPEN
           - 600s

         * - BLAZE_OROG
           - CEN4TH
           - 1s
           - OPEN
           - 9000s

         * - BLOWSNOW_c1b1D
           - WENO5
           - 0.5s
           - CYCL
           - 1200s

         * - SNOW_BLOW
           - WENO5
           - 1.5s
           - OPEN
           - 3h

         * - OCEAN_LES
           - CEN4TH
           - 30s / 10s
           - CYCL
           - 1h + 6h

         * -
           - CEN4TH
           - 5s
           - OPEN
           - 6h

         * - IBM/CUBE_FLUME_4
           - WENO5
           - 0.0175s
           - OPEN + recycling
           - 1000s

         * - IBM/CYLINDER
           - WENO5
           - 2.5s
           - OPEN + WALL
           - 100000s

         * - IBM/ICIF_OBJ
           - WENO5
           - 0.04s
           - OPEN
           - 100s

         * - IBM/MUST
           - WENO5
           - 0.02s
           - OPEN
           - 40s + 150s

         * -
           - WENO5
           - 0.02s
           - OPEN + recycling
           - 150s

         * - RECYCLING
           - CEN4TH
           - 1.5s
           - CYCL
           - 55.5h + 9999s

         * -
           - CEN4TH
           - 0.3s
           - OPEN + recycling
           - 9999s

         * - EOLIENNE_FAST (ADNR, ALM)
           - CEN4TH
           - 1s / 0.1s
           - CYCL
           - 10s

         * - EOL/ADNR/01-1WT
           - CEN4TH
           - 1s
           - CYCL
           - 3600s

         * - EOL/ADNR/02-1WT, 03-2WT
           - CEN4TH
           - 5s
           - CYCL
           - 3600s

         * -
           - CEN4TH
           - 1s
           - OPEN
           - 2400s

         * - EOL/ADR/01_1WT_opti
           - CEN4TH
           - 1s
           - CYCL
           - 306s

         * - EOL/ALM/01_1WT_low_res
           - CEN4TH
           - 0.05s
           - CYCL
           - 306.25s

         * - EOL/ALM/02_1WT_high_res
           - CEN4TH
           - 0.01s
           - CYCL
           - 306.25s

         * - EOL/ALM/03_2WT_and_Nest
           - CEN4TH
           - 5s / 1s
           - CYCL
           - 3600s

         * -
           - CEN4TH
           - 1s / 0.1s
           - OPEN
           - 2400s

   .. tab-item:: Physics

      .. list-table::
         :header-rows: 1
         :widths: 20 20 20 20 20 20 20

         * - Name
           - Surface
           - Rad.
           - Turb.
           - Shallow conv.
           - Micro.
           - Deep conv.

         * - COPT81
           - ideal flux (sea)
           - None
           - 3D-DELT
           - None
           - ICE3 / LIMA
           - None

         * - SUPERCELL
           - None
           - None
           - 3D-DEAR
           - None
           - ICE4 / LIMA
           - None

         * - STERAO
           - None
           - None
           - 3D-DELT
           - None
           - ICE3 + electricity (ELE4)
           - None

         * - KW78_ELEC
           - None
           - None
           - None
           - None
           - ICE3 / LIMA + electricity (ELE3 / ELE4)
           - None

         * - LIMA_2D
           - None
           - None
           - 3D-DELT
           - None
           - LIMA
           - None

         * - FOG_1D
           - ISBA
           - ECMW / ECRA
           - 1D-BL89
           - None
           - ICE3 / LIMA
           - None

         * - Reunion
           - SURFEX (real PGD)
           - ECMW
           - 1D-BL89
           - None
           - ICE3
           - None

         * - BLAZE (local)
           - SURFEX + Blaze
           - None
           - None
           - None
           - None
           - None

         * - BLAZE_OROG
           - SURFEX + Blaze
           - None
           - None
           - None
           - None
           - None

         * - BLOWSNOW_c1b1D
           - ISBA-Crocus + blowing snow
           - None
           - 1D-BL89
           - None
           - None
           - None

         * - SNOW_BLOW
           - ISBA-Crocus + blowing snow
           - FIXE
           - 3D-DEAR
           - None
           - ICE3
           - None

         * - OCEAN_LES
           - surface cooling (ocean)
           - None
           - 1D-DELT
           - None
           - None
           - None

         * -
           - surface cooling (ocean)
           - None
           - 3D-DELT
           - None
           - None
           - None

         * - IBM/CUBE_FLUME_4
           - IBM
           - None
           - 3D-DELT
           - None
           - None
           - None

         * - IBM/CYLINDER
           - IBM
           - None
           - None
           - None
           - None
           - None

         * - IBM/ICIF_OBJ
           - IBM + ideal flux
           - None
           - 3D-DEAR
           - None
           - None
           - None

         * - IBM/MUST
           - IBM
           - None
           - 3D-DEAR
           - None
           - None
           - None

         * - RECYCLING
           - SURFEX
           - None
           - 3D-HM21
           - None
           - None
           - None

         * - EOLIENNE_FAST
           - SURFEX
           - None
           - 3D-DEAR
           - None
           - None
           - None

         * - EOL/ADNR/ADR/ALM
           - SURFEX
           - None
           - 3D-HM21
           - None
           - None
           - None


Realistic cases
---------------------
Realistic cases are simulations based on a realistic description of the surface from research or operational surface databases
(PREP_PGD), with the initialization and the coupling of the atmosphere from operational data (forecast, analysis or reanalysis)
by PREP_REAL_CASE.

.. toctree::
   :maxdepth: 1

   REAL/AZF_2M/case_description.rst
   REAL/BIOMAIDO/case_description.rst
   REAL/CHARMEX/case_description.rst
   REAL/CYCLONE/case_description.rst
   REAL/DUST/case_description.rst
   REAL/FANNY/case_description.rst
   REAL/FOG_3D/case_description.rst
   REAL/FOREFIRE/case_description.rst
   REAL/HAIC/case_description.rst
   REAL/ICART2M/case_description.rst
   REAL/ICCARE_CORSE/case_description.rst
   REAL/KMAP/case_description.rst
   REAL/PANAME/case_description.rst
   REAL/SALT/case_description.rst
   REAL/TROCCINOX/case_description.rst
   REAL/XYNTHIA_2.5km/case_description.rst

.. tab-set::

   .. tab-item:: Grids

      .. list-table::
         :header-rows: 1
         :widths: 20 20 20 20 20

         * - Name
           - Nb pts
           - Dx
           - Dz
           - Location

         * - AZF_2M
           - 50x50x40
           - 2500m
           - 72m
           - South-West France

         * -
           - 120x90x40
           - 500m
           - 72m
           - Toulouse

         * - BIOMAIDO
           - 60x60x45
           - 8000m
           - 60m
           - La Réunion

         * -
           - 60x60x45
           - 2000m
           - 60m
           -

         * - CHARMEX (MEGAN)
           - 20x20x61
           - 50km
           - 10m
           - Western Europe

         * - CHARMEX (NO_MEGAN)
           - 20x20x61
           - 50km
           - 10m
           - Western Europe

         * -
           - 16x16x61
           - 12.5km
           - 10m
           -

         * - CYCLONE
           - 240x240x70
           - 4000m
           - 25m
           - Indian Ocean (20°S)

         * - DUST
           - 30x30x30
           - 30km
           - 100m
           - West Africa

         * - FANNY
           - 250x225x40
           - 2500m
           - 72m
           - South-East France

         * - FOG_3D
           - 300x300x34
           - 500m
           - 0.8m
           - Paris area

         * - FOREFIRE/01_MERGING_FRONTS
           - 30x20x50
           - 80m
           - 40m
           -

         * - HAIC
           - 360x250x70
           - 2500m
           - 30m
           - French Guiana

         * - HAIC_LIMADUST
           - 256x256x70
           - 4000m
           - 20m
           - French Guiana

         * - ICART2M
           - 30x30x60
           - 15km
           - 60m
           - North America (Great Lakes)

         * -
           - 60x60x60
           - 2500m
           - 60m
           -

         * - ICCARE_CORSE
           - 300x300x70
           - 2000m
           - 40m
           - Corsica

         * -
           - 600x800x70
           - 500m
           - 40m
           -

         * - KMAP
           - 150x150x50
           - 32km
           - 60m
           - Alps (MAP IOP2a)

         * -
           - 144x144x50
           - 8000m
           - 60m
           -

         * -
           - 160x160x50
           - 2000m
           - 60m
           -

         * - PANAME
           - 400x400x68
           - 1200m
           - 4m
           - Île-de-France - Paris

         * -
           - 400x400x68
           - 300m
           - 4m
           -

         * -
           - 300x300x68
           - 100m
           - 4m
           -

         * - SALT
           - 160x90x50
           - 25km
           - 60m
           - South-West Indian Ocean

         * -
           - 50x50x50
           - 5000m
           - 60m
           - La Réunion

         * - TROCCINOX
           - 100x100x70
           - 30km
           - 40m
           - South Brazil

         * - XYNTHIA_2.5km
           - 225x225x46
           - 2500m
           - 18m
           - South-West France

   .. tab-item:: Dynamics

      .. list-table::
         :header-rows: 1
         :widths: 20 20 20 20 20 20

         * - Name
           - Wind Advection
           - Dt
           - Duration
           - Date
           - Init/Cpl

         * - AZF_2M
           - CEN4TH
           - 10s
           - 1h
           - 2001-09-21
           - IFS

         * -
           - CEN4TH
           - 2s
           -
           -
           -

         * - BIOMAIDO
           - WENO5
           - 30s
           - 6h
           - 2019-03-28
           - IFS + CAMS

         * -
           - WENO5
           - 6s
           -
           -
           -

         * - CHARMEX (MEGAN)
           - WENO5
           - 60s
           - 1h
           - 2014-06-30
           - IFS + MOZART

         * - CHARMEX (NO_MEGAN)
           - WENO5
           - 30s
           - 12h
           - 2014-06-30
           - IFS + MOZART

         * -
           - WENO5
           - 30s
           - 9h
           -
           - domain 1

         * - CYCLONE
           - CEN4TH
           - 5s
           - 48h
           -
           - ideal + bogus

         * - DUST
           - WENO5
           - 120s
           - 72h
           - 2000-09-24
           - IFS

         * - FANNY
           - WENO5
           - 10s to 60s
           - 24h
           - 2008-09-03
           - AROME

         * - FOG_3D
           - CEN4TH
           - 4s
           - 12h
           - 2009-02-27
           - AROME

         * - FOREFIRE/01_MERGING_FRONTS
           - CEN4TH
           - 0.5s
           - 1800s
           -
           -

         * - HAIC
           - CEN4TH
           - 10s
           - 24h
           - 2015-05-29
           - AROME

         * - HAIC_LIMADUST
           - CEN4TH
           - 3s
           - 18h
           - 2015-05-16
           - IFS + CAMS

         * - ICART2M
           - default
           - 120s
           - 6h
           - 2004-08-10
           - IFS + MOCAGE

         * -
           - default
           - 30s
           - 3h
           -
           -

         * - ICCARE_CORSE
           - WENO5
           - 12s / 5s
           - 30h
           - 2016-10-13
           - IFS + CAMS

         * -
           - WENO5
           - 4s / 1.7s
           -
           -
           -

         * - KMAP
           - WENO5
           - 5s
           - 12h
           - 1999-09-17
           - IFS

         * -
           - WENO5
           - 2.5s
           -
           -
           -

         * -
           - WENO5
           - 1.25s
           -
           -
           -

         * - PANAME
           - WENO3
           - 20s
           - 24h
           - 2023-07-12
           - AROME

         * -
           - WENO3
           - 5s
           -
           -
           -

         * -
           - CEN4TH
           - 1.7s
           -
           -
           -

         * - SALT
           - CEN4TH
           - 40s
           - 18h
           - 2018-01-18
           - IFS

         * -
           - CEN4TH
           - 8s
           -
           -
           -

         * - TROCCINOX
           - CEN4TH
           - 60s
           - 24h
           - 2005-02-04
           - IFS

         * - XYNTHIA_2.5km
           - CEN4TH
           - 4s
           - 9h
           - 2010-02-27
           - ALADIN

   .. tab-item:: Physics

      .. list-table::
         :header-rows: 1
         :widths: 20 20 20 20 20 20 20 20

         * - Name
           - Surface
           - Rad.
           - Turb.
           - Shallow conv.
           - Micro.
           - Deep conv.
           - Aerosols / chemistry

         * - AZF_2M
           - SURFEX
           - ECRA
           - 1D-BL89
           - EDKF
           - ICE3
           - None
           - PASPOL tracers

         * -
           - SURFEX
           - ECRA
           - 1D-BL89
           - None
           - ICE3
           - None
           - PASPOL tracers

         * - BIOMAIDO
           - SURFEX
           - ECMW
           - 1D-BL89
           - EDKF
           - LIMA
           - None
           - ReLACS + ORILAM + sea salt + DMS

         * - CHARMEX
           - SURFEX (+ MEGAN)
           - ECMW
           - 1D-BL89
           - EDKF
           - ICE3
           - KAFR
           - ReLACS3 + ORILAM

         * - CYCLONE
           - SEAFLX ECUME + 1D ocean
           - ECMW
           - 1D-BL89
           - KAFR
           - ICE3
           - None
           - None

         * - DUST
           - SURFEX (dust emission)
           - ECMW
           - 1D-BL89
           - KAFR
           - ICE3
           - KAFR
           - dust

         * - FANNY
           - SURFEX
           - ECMW / ECRA
           - 1D-BL89
           - EDKF
           - ICE3 / LIMA
           - None
           - None (CAMS for LIMA_CAMS)

         * - FOG_3D
           - SURFEX
           - ECMW / ECRA
           - 1D-BL89
           - None
           - ICE3 / LIMA
           - None
           - None

         * - FOREFIRE/01_MERGING_FRONTS
           - SURFEX + ForeFire
           - ECMW
           - 3D-DELT
           - None
           - ICE3
           - None
           - None

         * - HAIC
           - SURFEX
           - ECMW
           - 1D-BL89
           - EDKF
           - ICE3 / LIMA
           - None
           - None

         * - HAIC_LIMADUST
           - SURFEX
           - ECRA
           - 1D-BL89
           - EDKF
           - LIMA
           - None
           - dust + CAMS

         * - ICART2M
           - SURFEX
           - ECMW
           - 1D-BL89
           - EDKF
           - ICE3
           - KAFR
           - ReLACS

         * -
           - SURFEX
           - ECMW
           - 1D-BL89
           - EDKF
           - ICE3
           - None
           - ReLACS

         * - ICCARE_CORSE
           - SURFEX
           - ECMW
           - 1D-BL89
           - EDKF
           - LIMA
           - None
           - dust + sea salt

         * -
           - SURFEX
           - ECMW
           - 3D-BL89
           - None
           - LIMA
           - None
           - dust + sea salt

         * - KMAP
           - SURFEX
           - ECRA
           - 1D-BL89
           - None
           - ICE3
           - KAFR
           - None

         * -
           - SURFEX
           - ECRA
           - 1D-BL89
           - None
           - ICE3
           - KAFR
           - None

         * -
           - SURFEX
           - ECRA
           - 1D-BL89
           - EDKF
           - ICE3
           - None
           - None

         * - PANAME
           - SURFEX (TEB-BEM)
           - ECMW
           - 1D-HM21
           - EDKF
           - ICE3
           - None
           - None

         * -
           - SURFEX (TEB-BEM)
           - ECMW
           - 3D-HM21
           - None
           - ICE3
           - None
           - None

         * -
           - SURFEX (TEB-BEM)
           - ECMW
           - 3D-HM21
           - None
           - ICE3
           - None
           - None

         * - SALT
           - SURFEX
           - ECMW
           - 1D-BL89
           - KAFR
           - ICE3
           - KAFR
           - sea salt

         * - TROCCINOX
           - SURFEX
           - ECMW
           - 1D-BL89
           - None
           - ICE3
           - KAFR + LNOx
           - None

         * - XYNTHIA_2.5km
           - SURFEX
           - ECMW
           - 1D-BL89
           - EDKF
           - ICE3
           - None
           - None

Technical cases
---------------------
Technical cases are demonstration use-cases of a specific technical pipeline.

.. toctree::
   :maxdepth: 1

   TECHNICAL/16JAN/case_description.rst
   TECHNICAL/DOUBLE_GRIDNESTING/case_description.rst
   TECHNICAL/GRIB/case_description.rst
   TECHNICAL/STATIONS_PROF_BALLON_AIRCR_4doms/case_description.rst

.. tab-set::

   .. tab-item:: Cases

      .. list-table::
         :header-rows: 1
         :widths: 20 20 20 20

         * - Name
           - Location
           - Domains
           - Pipeline tested

         * - 16JAN
           - hpc
           - 36 km + 9 km
           - real-case chain with SPAWNING of a child domain from an output during the run, two-way nesting, DIAG

         * - DOUBLE_GRIDNESTING
           - local
           - 7.5 km + 2.5 km then 2.5 km + 500 m
           - two-domain simulation forced by another two-domain Meso-NH simulation (offline nesting)

         * - GRIB
           - hpc
           - 2.5 km
           - PREP_REAL_CASE from all the supported GRIB sources (IFS, ERA5, ARPEGE, AROME, GFS, HRRR, ICON)

         * - STATIONS_PROF_BALLON_AIRCR_4doms
           - local
           - 10 / 5 / 2.5 / 1.25 km
           - stations, profilers, probes, balloons and aircraft outputs across 4 nested domains and a restart
