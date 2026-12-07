Wildland fire spread with ForeFire (FOREFIRE)
==============================================

Case description
----------------
The FOREFIRE cases test the coupling of Meso-NH with **ForeFire**, an external fire spread library (``LFOREFIRE=T``): ForeFire
propagates the fire front as a Lagrangian front-tracking interface, with a rate of spread computed from the fuel, the terrain
slope and the near-surface wind given by Meso-NH, and returns to the atmosphere the heat and smoke fluxes released by the fire
(Filippi et al., 2009). ForeFire reads its own case files (``*.ff``, fuel and landscape NetCDF files) in the ``ForeFire``
sub-directories.

Compared with Blaze (fire model embedded in Meso-NH, see BLAZE), ForeFire is designed for real large fires on real terrain with
nested domains down to a few tens of metres. The cases range from idealized tests to the **Pedrógão Grande fire** (Portugal,
17 June 2017):

- local, idealized: merging fire fronts on a small domain (01_MERGING_FRONTS), pyro-convection set-up (01_PYROCB, KPROUT);
- local, real: two nested domains (3200 m / 800 m) on the 16 January 1998 case (02_NESTED_REAL) and on Pedrógão Grande
  (03_NESTED_PEDROGAO_LOWRES), and a template to build a new fire case (04_NESTED_LOWRES, see its ``ReadME.md``);
- HPC, real: Pedrógão Grande at high resolution with 2 domains (800 m / 160 m), 3 domains (2000 m / 400 m / 80 m) or a single
  120 m domain.

.. warning::

   Meso-NH must be compiled with ForeFire (the ForeFire library is not part of the Meso-NH sources). The post-processing steps
   produce VTK files for ParaView and a PDF report (Python environment needed).

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/FOREFIRE

        - :dir:`folder` 01_MERGING_FRONTS : 001_prep_ideal_case, 002_mesonh (with ForeFire case files)
        - :dir:`folder` 01_PYROCB, KPROUT : idealized initial states built from an image (``makePIdealFromImage.py``)
        - :dir:`folder` 02_NESTED_REAL : PGD, nest, ARPEGE initial state, spawning, two-domain run with fire, VTK
        - :dir:`folder` 03_NESTED_PEDROGAO_LOWRES : PGD and nest, ECMWF initial state, 6 h spin-up of domain 1, spawning, two-domain run with fire, VTK, PDF report
        - :dir:`folder` 04_NESTED_LOWRES : template for a new case (see ``ReadME.md``)

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/FOREFIRE

        - :dir:`folder` 01_NESTED_PEDROGAO_2DOMAINS_HIGHRES, 02_NESTED_PEDROGAO_3DOMAINS_HIGHRES, 03_NESTED_PEDROGAO_1DOMAIN_HIGHRES

   Each configuration is run with ``make`` (the Makefile chains the steps).

Configuration
----------------
.. csv-table::
   :header: Configuration, Grid(s), Time step, Duration, Turbulence
   :widths: 25, 30, 15, 15, 15

   01_MERGING_FRONTS, 30 x 20 x 50 (80 m ; idealized orography), 0.5 s, 1800 s, 3D (DELT)
   02_NESTED_REAL, 3200 m (48 x 64) + 800 m, 20 s / 5 s, 3600 s, 1D (BL89) / 3D (DELT)
   03_NESTED_PEDROGAO_LOWRES, 3200 m (40 x 40) + 800 m, 20 s / 5 s, 6 h spin-up + 10 h with fire, 1D (BL89) / 3D (DELT)
   04_NESTED_LOWRES, 3200 m (40 x 40) + 800 m, 20 s / 5 s, 13.5 h, 1D (BL89) / 3D (DELT)
   hpc/01 (2 domains), 800 m (150 x 150) + 160 m (150 x 150), 8 s / 2 s, 6 h spin-up + 9 h with fire, 3D (DELT)
   hpc/02 (3 domains), 2000 m (120 x 120) + 400 m (150 x 150) + 80 m (300 x 300), 10 s / 5 s / 1 s, 6 h spin-up + 9 h with fire, 1D (BL89) / 3D (DELT)
   hpc/03 (1 domain), 120 m (200 x 200), 2 s, 6 h spin-up + 9 h with fire, 3D (DELT)

Common settings: 50 vertical levels (30 to 60 m at the ground), CEN4TH + RKC4 advection for momentum and PPM_01 for scalars,
ICE3 microphysics, ECMW radiation, no convection scheme, ECMWF (Pedrógão, 17 June 2017) or ARPEGE (16 January 1998) initial and
boundary conditions for the real cases.

Steps
----------------
.. csv-table::
   :header: Step (real cases), Description
   :widths: 30, 50

   001_pgd, PGD of the domains and PREP_NEST_PGD (``run_build_pgd_and_nest``)
   002_ecmwf2MNH, initial and coupling files of domain 1 (``run_ecmwf2mnh_xyz``)
   003_runM1, spin-up of domain 1 without fire (``run_run_mnh_M1``)
   004_spawn_real (005_spawn_real23), SPAWNING and PREP_REAL_CASE of the inner domains
   005_runFIRE (006_runFIRE), coupled atmosphere-fire run (``run_run_mnh_fire``)
   006_paraviewVTK / 007_pdfreport, VTK files for ParaView and PDF report

Specificities
----------------
**Scientific specificities**

- Fire front propagation driven by the wind and the terrain, merging of fire fronts
- Fire-induced convection (pyro-convection) and plume rise over a real large fire

**Technical specificities**

- Coupling with the external ForeFire library (``LFOREFIRE=T``) and ForeFire case files
- Nested real-case chain with a spin-up of the coarse domain before the ignition
- Visualization of the fire front and of the 3D atmospheric fields with ParaView

Validation
----------------
The post-processing produces VTK files (fire front, wind, plume) for ParaView and, for the Pedrógão cases, a PDF report with the
fire front evolution and atmospheric fields, to be compared with the observed fire progression.

Numerical resources
--------------------
The local cases run on a workstation (the preparation steps on 1 core; the runs on a few cores, from minutes to a few hours
for the real ones). In the HPC cases, the Meso-NH runs (spin-up and fire runs) are launched with the ``RUN_MNH_150p`` scripts on
150 cores; the preparation steps run on 1 core.

References
----------------
- Filippi, J.-B., F. Bosseur, C. Mari, C. Lac, P. Le Moigne, B. Cuenot, D. Veynante, D. Cariolle, and J.-H. Balbi, 2009: Coupled atmosphere-wildland fire modelling. Journal of Advances in Modeling Earth Systems, 1, 11.
- :cite:t:`santoni_wildland_2011`
