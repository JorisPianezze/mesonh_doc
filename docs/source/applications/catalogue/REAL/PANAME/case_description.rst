Urban boundary layer over Paris (PANAME)
=========================================

Case description
----------------
The PANAME case simulates a summer day over the Paris region (12 July 2023, 00 UTC to 13 July 00 UTC) in the framework of the
PANAME initiative (PAris region urbaN Atmospheric observations and models for Multidisciplinary rEsearch), with three two-way
nested domains at 1200 m, 300 m and 100 m. The model is initialized and coupled every 3 h with the AROME analyses, and the city is
represented by the Town Energy Balance scheme TEB with the Building Energy Model and urban gardens.

The case is the reference for urban meteorology in Meso-NH: urban heat island, urban boundary layer and its interaction with
the surface energy balance, down to the hectometric scale (100 m) where the 3D turbulence scheme with the HM21 mixing length is
used in the grey zone of turbulence.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/PANAME

        - :dir:`folder` 000_get_external_files : download of the physiographic and AROME files
        - :dir:`folder` 001_pgd1, 002_pgd2, 003_pgd3, 004_nest_pgd : physiographic files of the three domains
        - :dir:`folder` 005_coupling1 : initial and coupling files of domain 1 (AROME, every 3 h)
        - :dir:`folder` 006_spawning12, 007_coupling2, 008_spawning23, 009_coupling3 : initial files of domains 2 and 3
        - :dir:`folder` 010_run : three-domain run (``run_mesonh_xyz_mod123``)
        - :dir:`folder` 011_python : plots

   The input files can be downloaded from
   http://mesonh.aero.obs-mip.fr/mesonh/dir_doc/dir_namelist_examples/GRIB_KTEST/PHYSIO_AND_AROME_PANAME.tar.gz.

Configuration
----------------
.. csv-table::
   :header: Parameter, Domain 1, Domain 2, Domain 3
   :widths: 25, 25, 25, 25

   Grid, Mercator projection centred on Paris (48.86°N / 2.35°E), same, same
   Horizontal grid, 400 x 400 (1200 m: 480 km), 400 x 400 (300 m: 120 km ; ratio 4), 300 x 300 (100 m: 30 km ; ratio 3)
   Vertical grid, 68 levels: 4 m at the ground stretched to 500 m, same, same
   Initial / boundary conditions, AROME analyses every 3 h, domain 1, domain 2
   Integration length, 86400 s (24 h), same, same
   Time step, 20 s, 5 s, 1.7 s
   Advection (momentum), WENO3 + RK53, WENO3 + RK53, CEN4TH + RKC4
   Turbulence, TKEL 1D (HM21), TKEL 3D (HM21), TKEL 3D (HM21)
   Shallow convection, EDKF, NONE, NONE
   Cloud scheme, ICE3 (``LRED=T`` ; ``LSNOW_T=T``), same, same
   Radiation, ECMW, ECMW, ECMW
   Deep convection, NONE, NONE, NONE
   Surface, SURFEX: ISBA + TEB with BEM and gardens, same, same

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   000_get_external_files, transfer script
   001_pgd1 / 002_pgd2 / 003_pgd3, run_pgd1 / run_pgd2 / run_pgd3
   004_nest_pgd, run_nest_pgd
   005_coupling1, run_preal_xyz_1
   006_spawning12 / 007_coupling2, run_spawning_xyz_1_2 / run_preal_xyz
   008_spawning23 / 009_coupling3, run_spawning_xyz_2_3 / run_preal_xyz
   010_run, run_mesonh_xyz_mod123
   011_python, run_python

Specificities
----------------
**Scientific specificities**

- Diurnal cycle of the urban boundary layer and urban heat island of Paris on a summer day
- Turbulence in the grey zone (300 m) and resolved (100 m) with the HM21 mixing length

**Technical specificities**

- Triple two-way nesting from 1200 m to 100 m run together (``NDTRATIO`` 4 and 3)
- TEB urban scheme with Building Energy Model (``CBEM='BEM'``) and gardens (``LGARDEN=T``)
- Fine vertical grid (4 m) for the urban canopy

Validation
----------------
The figures show the 2 m temperature and humidity, the surface radiative temperature, the downward short- and long-wave
radiation, the cloud fraction and the TKE over the three domains, to check the urban heat island and the consistency between the
domains.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   PANAME, nest_pgd, 1 node / 16 cores, 5 min
   PANAME, prep_real_case (domains 1 / 2 / 3), 8 / 10 / 20 cores, 45 min each
   PANAME, 010_run, 11 nodes / 1400 cores, 12 h

References
----------------
- :cite:t:`masson_physically-based_2000` (TEB)
- :cite:t:`schoetter_multi-layer_2020`
