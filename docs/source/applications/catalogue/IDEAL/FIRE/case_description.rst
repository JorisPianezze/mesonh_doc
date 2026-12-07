Marine stratocumulus clouds (FIRE)
===================================

Case description
----------------
The case referred to as FIRE/REF was developed within the European Project on Cloud Systems in Climate Models (EUROCS) to study
the diurnal cycle of stratocumulus. It is based on observations collected in July 1987 during the First International Satellite
Cloud Climatology Project (ISCCP) Regional Experiment (FIRE), off the coast of California, more specifically during the FIRE-I
observing period (see Duynkerke et al. 2004 and references therein).

FIRE is the reference Meso-NH case for a **cloud-topped marine boundary layer driven by cloud-top radiative cooling**, where the
coupling between radiation, warm microphysics (drizzle) and turbulence controls the cloud. Over 25 h the cloud thins during the
day (solar absorption, decoupling) and thickens again at night. It is therefore the case used to evaluate the warm two-moment
microphysics schemes (KHKO, LIMA), the cloud optical properties of the radiation schemes (ECMWF vs ecRad) and, in LES, the
advection/time schemes.

.. warning::

   The 3D configuration requires MPI parallelization; the 1D configuration runs on a single core.
   The 1D configuration requires a ``make user`` compilation (``VER_USER=FIRE_1D``) with the routine
   ``mode_set_conc_lima.f90`` provided in ``FIRE_1D/SOURCES``.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/FIRE_1D

        - :dir:`folder` KHKO, KHKO_MALA, LIMA_ECRAD, LIMA_MALA : one directory per variant, each with 001_prep_ideal, 002_mesonh, 003_python
        - :dir:`folder` SOURCES : user routine to compile with ``make user``

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/FIRE

        - :dir:`folder` CEN4TH_LEFR, CEN4TH_RKC4, CEN4TH_RKC4_LIMA_ECRAD, WENO5 : one directory per variant (``run_prep_ideal`` then ``run_mesonh``)
        - :dir:`folder` PYTHON : plotting scripts

   The different steps must be performed in the order indicated by the directory numbers (``make`` in each local variant).
   On the cluster, ``run_prep_ideal`` submits ``run_mesonh``.

Configuration
----------------
.. csv-table::
   :header: Parameter, 1D (FIRE_1D), 3D (FIRE)
   :widths: 30, 30, 30

   Horizontal grid, 1 x 1 (2500 m), 50 x 50 (50 m: 2.5 km x 2.5 km)
   Vertical grid, 120 levels (constant 10 m: top at 1200 m), 120 levels (constant 10 m)
   Integration length, 90000 s (25 h), 90000 s (25 h)
   Time step, 120 s, 1 s (CEN4TH) / 5 s (WENO5)
   Advection (momentum), CEN4TH + RKC4, CEN4TH + RKC4 / CEN4TH + LEFR / WENO5 + RK53
   Lateral boundary conditions, cyclic, cyclic
   Turbulence, TKEL 1D (BL89), TKEL 3D (DEAR)
   Shallow convection, EDKF, NONE
   Cloud scheme, KHKO or LIMA, KHKO or LIMA
   Deep convection, NONE, NONE
   Radiation, ECMW or ECRA, ECMW or ECRA
   Surface, sea (SEAFLX) with SST = 289 K, sea (SEAFLX) with SST = 289 K
   LES diagnostics, LLES_MEAN, LLES_MEAN

Declination
-------------
.. csv-table::
   :header: Configuration, Cloud scheme, Radiation, Cloud optical properties (LW / SW), Other
   :widths: 25, 15, 15, 25, 20

   FIRE_1D/KHKO, KHKO, ECMW (dt = 360 s), SAVI / FOUQ,
   FIRE_1D/KHKO_MALA, KHKO, ECMW (dt = 150 s), MALA / MALA,
   FIRE_1D/LIMA_ECRAD, LIMA, ECRA (dt = 150 s), MALA / MALA, LPTSPLIT=T
   FIRE_1D/LIMA_MALA, LIMA, ECMW (dt = 150 s), MALA / MALA, LPTSPLIT=F
   FIRE/CEN4TH_RKC4, KHKO, ECMW (dt = 60 s), SMSH / FOUQ, CEN4TH + RKC4
   FIRE/CEN4TH_LEFR, KHKO, ECMW (dt = 60 s), SMSH / FOUQ, CEN4TH + Leapfrog
   FIRE/CEN4TH_RKC4_LIMA_ECRAD, LIMA, ECRA (dt = 150 s), MALA / MALA, CEN4TH + RKC4 ; LPTSPLIT=T
   FIRE/WENO5, KHKO, ECMW (dt = 150 s), SMSH / FOUQ, WENO5 + RK53

Steps
----------------
.. csv-table::
   :header: Step, Script (local / hpc)
   :widths: 30, 30

   001_prep_ideal, run_prep_ideal_case_xyz / run_prep_ideal
   002_mesonh, run_mesonh_xyz / run_mesonh
   003_python, run_python / PYTHON/run_python

Specificities
----------------
**Scientific specificities**

- Marine stratocumulus with cloud-top radiative cooling and diurnal cycle (solar absorption during the day)
- Sea surface temperature prescribed at 289 K
- Large-scale forcing: geostrophic wind and large-scale subsidence
- Warm microphysics: two-moment KHKO (Khairoutdinov-Kogan) or LIMA, with drizzle
- Radiation: ECMWF scheme vs ecRad, and several cloud optical property parameterizations

**Technical specificities**

- 1D: single column with 120 levels; a user routine is needed to initialize the LIMA/KHKO concentrations
- 3D: 50 x 50 x 120 points; comparison of advection schemes (CEN4TH+RKC4, CEN4TH+LEFR, WENO5+RK53)
- ``CSEA='SEAFLX'`` with uniform SST (``XSST_UNIF``)
- LES diagnostics (``NAM_LES``) used by the plots

Validation
----------------
The case checks that the stratocumulus layer is maintained and that its diurnal cycle is reproduced. The plots compare the
variants against each other (and the 1D runs against the LES):

- time series of the liquid water path (LWP),
- profiles of liquid water potential temperature, total water, cloud and rain water (MEAN_THL, MEAN_RT, MEAN_RC, MEAN_RR),
- wind profiles and subgrid fluxes (SBG_WTHL, SBG_WRT), mass flux (MEAN_MF) in 1D.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos, 128 cores per node).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   FIRE_1D (each variant), prep + run, 1 core, a few minutes
   FIRE (each variant), prep_ideal, 1 core, 10 min
   FIRE (each variant), mesonh, 4 nodes / 256 cores, 3 h to 4 h

References
----------------
- Chlond, A., F. Muller and I. Sednev, 2004: Numerical simulation of the diurnal cycle of marine stratocumulus during FIRE - An LES and SCM modelling study. Quarterly Journal of the Royal Meteorological Society, 130(604), 3297-3321.
- Duynkerke, P. G., S. R. de Roode, M. C. van Zanten, J. Calvo, J. Cuxart, S. Cheinet, A. Chlond, H. Grenier, P. J. Jonker, M. Köhler, G. Lenderink, D. Lewellen, C.-L. Lappen, A. P. Lock, C.-H. Moeng, F. Müller, D. Olmeda, J.-M. Piriou, E. Sanchez and I. Sednev, 2004: Observations and numerical simulations of the diurnal cycle of the EUROCS stratocumulus case. Quarterly Journal of the Royal Meteorological Society, 130(604), 3269-3296.
- :cite:t:`vie_lima_2016` (LIMA)
- :cite:t:`geoff2007` (KHKO in Meso-NH)
