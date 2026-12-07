Land shallow cumulus convection (ARM)
================================================

Case description
----------------
The case referred to as ARMCU focuses on the diurnal cycle of shallow cumulus over land. It is based on an idealisation of the
measurements made at the Atmospheric Radiation Measurement (ARM) program Southern Great Plains (SGP) site on 21 June 1997. It has
been used in the large-eddy simulation intercomparison study of Brown et al. (2002) and in the single column model
intercomparison study of Lenderink et al. (2004).

Contrary to BOMEX (steady marine cumulus), ARMCU is a **transient** case: the surface fluxes follow a diurnal cycle, a dry
convective boundary layer develops in the morning, cumulus clouds form around midday and decay in the late afternoon. It is the
reference case to evaluate the transition between dry and cloudy convection in the mass-flux scheme (EDKF,
:cite:t:`pergaud_parameterization_2009`) and the conditional sampling of thermals with passive tracers
(:cite:t:`couvreux_resolved_2010`). The 3D configuration at 500 m also tests the HM21 mixing length in the grey zone of
turbulence (:cite:t:`honnert_atmospheric_2020`).

.. warning::

   The 3D configurations require MPI parallelization; the 1D configuration runs on a single core.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/ARMCU_1D_CONDSAMP

        - :dir:`folder` 001_prep_ideal : directory to prepare the initial condition
        - :dir:`folder` 002_mesonh : directory to run the model
        - :dir:`folder` 003_python : directory to plot the figures

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/ARMCU_LES

        - :dir:`folder` DEAR : LES at 100 m (``run_prep_ideal``, ``run_mesonh``, ``run_python``)
        - :dir:`folder` HM21 : simulation at 500 m with the HM21 mixing length (same scripts)

   The different steps must be performed in the order indicated by the directory numbers (``make`` in the local case).
   On the cluster, ``run_prep_ideal`` submits ``run_mesonh``.

Configuration
----------------
.. csv-table::
   :header: Parameter, 1D (ARMCU_1D_CONDSAMP), 3D (ARMCU_LES/DEAR), 3D (ARMCU_LES/HM21)
   :widths: 25, 25, 25, 25

   Horizontal grid, 1 x 1 (40 km), 64 x 64 (100 m: 6.4 km), 64 x 64 (500 m: 32 km)
   Vertical grid, 100 levels (constant 40 m: top at 4 km), same, same
   Integration length, 54000 s (15 h), 43200 s (12 h), 43200 s (12 h)
   Time step, 100 s, 2 s, 2 s
   Advection (momentum), CEN4TH + RKC4, CEN4TH + RKC4, CEN4TH + RKC4
   Lateral boundary conditions, cyclic, cyclic, cyclic
   Turbulence, TKEL 1D (BL89), TKEL 3D (DEAR), TKEL 3D (HM21)
   Shallow convection, EDKF, NONE, NONE
   Cloud scheme, ICE3, ICE3, ICE3
   Deep convection, NONE, NONE, NONE
   Radiation, NONE, NONE, NONE
   Conditional sampling, LCONDSAMP (3 tracers), LCONDSAMP, LCONDSAMP

Steps
----------------
.. csv-table::
   :header: Step, Script (local / hpc)
   :widths: 30, 30

   001_prep_ideal, run_prep_ideal_case_xyz / run_prep_ideal
   002_mesonh, run_mesonh_xyz / run_mesonh
   003_python, run_python / run_python

Specificities
----------------
**Scientific specificities**

- Diurnal cycle of continental shallow cumulus (dry CBL in the morning, cumulus from midday to the late afternoon)
- Idealized forcing with time-varying surface sensible and latent heat fluxes (``NAM_IDEAL_FLUX``)
- Large-scale forcing: geostrophic wind and advective tendencies of θ and r\ :sub:`v` (``NAM_FRC``)

**Technical specificities**

- Cyclic boundary conditions
- Conditional sampling of thermals with 3 passive tracers (``NAM_CONDSAMP``)
- LES diagnostics averaged every hour (from 1 h to 12 h in 3D, to 9 h in 1D)
- 3D at 500 m: test of the HM21 mixing length in the grey zone of turbulence

Validation
----------------
The figures compare the 1D column with the LES (resolved + subgrid):

- profiles of mean quantities: MEAN_THL, MEAN_RT, MEAN_RC, MEAN_RR, MEAN_U, MEAN_V, MEAN_W,
- subgrid flux profiles SBG_WTHL, SBG_WRT and mass flux MEAN_MF,
- conditionally sampled tracer (MEAN_SV) and cloud fraction at different times of the diurnal cycle.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos, 128 cores per node).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   ARMCU_1D_CONDSAMP, prep + run, 1 core, a few minutes
   ARMCU_LES/DEAR, prep_ideal / mesonh, 32 cores / 2 nodes - 128 cores, 1 h / 2 h
   ARMCU_LES/HM21, prep_ideal / mesonh, 32 cores / 2 nodes - 128 cores, 1 h / 6 h

References
----------------
- Brown, A. R., R. T. Cederwall, A. Chlond, P. G. Duynkerke, J. C. Golaz, M. Khairoutdinov, D. C. Lewellen, A. P. Lock, M. K. MacVean, C. H. Moeng, R. A. J. Neggers, A. P. Siebesma, and B. Stevens, 2002: Large-eddy simulation of the diurnal cycle of shallow cumulus convection over land. Quarterly Journal of the Royal Meteorological Society, 128(582), 1075-1093.
- Lenderink, G., A. P. Siebesma, S. Cheinet, S. Irons, C. G. Jones, P. Marquet, F. Müller, D. Olmeda, J. Calvo, E. Sanchez, and P. M. M. Soares, 2004: The diurnal cycle of shallow cumulus clouds over land: A single-column model intercomparison study. Quarterly Journal of the Royal Meteorological Society, 130(604), 3339-3364.
- :cite:t:`pergaud_parameterization_2009`
- :cite:t:`couvreux_resolved_2010`
