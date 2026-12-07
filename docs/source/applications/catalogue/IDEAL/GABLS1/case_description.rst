Stable nocturnal boundary layer (GABLS1)
=========================================

Case description
----------------
The first GEWEX Atmospheric Boundary Layer Study case (GABLS1) simulates a moderately stable boundary layer driven by a
prescribed surface cooling (0.25 K h\ :sup:`-1`) under a constant geostrophic wind (8 m s\ :sup:`-1`) at 73°N, in the
idealized Arctic conditions of the LES intercomparison of :cite:t:`beare_intercomparison_2006` and of the single-column
intercomparison of Cuxart et al. (2006). The boundary layer reaches a quasi-steady state after about 8-9 h, with a depth of
about 200 m and a low-level jet at its top.

The stable boundary layer is the regime where turbulence schemes are the most sensitive to the mixing length and where LES needs
the finest resolution (here 2 m). GABLS1 is therefore the reference case to evaluate the mixing lengths of the 1D turbulence
scheme (BL89 vs RM17, :cite:t:`rodier_evaluation_2017`) against the LES.

.. warning::

   The 3D configuration requires MPI parallelization; the 1D configuration runs on a single core.
   Both configurations need a ``make user`` compilation (``VER_USER=GABLS1``) with the routine ``coupling_tsz0n.F90``
   provided in ``GABLS1/SOURCES/GABLS1`` (surface temperature and roughness prescribed through ``NAM_DATA_TSZ0``).
   The script ``integration_cases/tools/set_profile_user.sh`` creates the corresponding profile.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/GABLS1

        - :dir:`folder` 1D : PRE_IDEA1.nam, EXSEG1.nam_BL89, EXSEG1.nam_RM17 (``run_prep_ideal_case`` then ``run_mesonh``)
        - :dir:`folder` 3D : PRE_IDEA1.nam, EXSEG1.nam (``run_prep_ideal_case`` then ``run_mesonh``)
        - :dir:`folder` PYTHON : comparison of the 1D runs with the LES (``run_python``)
        - :dir:`folder` SOURCES : user routine

   ``run_prep_ideal_case`` submits ``run_mesonh``. The plots are made on a local computer once both configurations have run (see ``readme_plot``).

Configuration
----------------
.. csv-table::
   :header: Parameter, 1D, 3D
   :widths: 30, 30, 30

   Horizontal grid, 1 x 1, 100 x 100 (2 m: 200 m x 200 m)
   Vertical grid, 155 levels: 2 m up to 250 m then stretched to 6 m, same
   Integration length, 32400 s (9 h), 32400 s (9 h)
   Time step, 10 s, 0.2 s
   Advection (momentum / scalars), CEN4TH / PPM_01, CEN4TH / PPM_01
   Lateral boundary conditions, cyclic, cyclic
   Turbulence, TKEL 1D (BL89 or RM17), TKEL 3D (DEAR)
   Shallow convection, NONE, NONE
   Cloud scheme, NONE, NONE
   Radiation, NONE, NONE
   Surface, ISBA with prescribed T\ :sub:`s` and z\ :sub:`0` (NAM_DATA_TSZ0), same
   Large-scale forcing, geostrophic wind (LGEOST_UV_FRC), same

Declination
-------------
.. csv-table::
   :header: Configuration, Turbulence
   :widths: 30, 30

   GABLS1/1D (EXSEG1.nam_BL89), TKEL 1D with BL89 mixing length
   GABLS1/1D (EXSEG1.nam_RM17), TKEL 1D with RM17 mixing length
   GABLS1/3D, TKEL 3D with DEAR mixing length (LES)

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   prep_ideal_case (1D and 3D), run_prep_ideal_case
   mesonh (1D and 3D), run_mesonh
   PYTHON, run_python

Specificities
----------------
**Scientific specificities**

- Moderately stable boundary layer at high latitude (73°N), surface cooling of 0.25 K h\ :sup:`-1`
- Geostrophic forcing of 8 m s\ :sup:`-1`, development of a low-level jet at the top of the stable layer
- Very high vertical resolution (2 m) in the boundary layer

**Technical specificities**

- 1D: single column, two mixing lengths from the same initial state
- 3D: 100 x 100 x 155 points with 2 m isotropic resolution, 0.2 s time step
- Surface temperature and roughness prescribed through ``NAM_DATA_TSZ0`` (user routine ``coupling_tsz0n.F90``)
- LES diagnostics (``LLES_MEAN``) in both configurations

Validation
----------------
The case validates the turbulence scheme in stable conditions. The figures (``plot_GABLS1_1D_wthLES.py``) compare the 1D BL89
and RM17 runs with the LES (resolved + subgrid):

- profiles of potential temperature and wind (low-level jet),
- heat and momentum fluxes, θ variance,
- TKE and eddy diffusivities (SBG_KM, SBG_KH), i.e. the depth of the stable boundary layer.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos, 128 cores per node).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   GABLS1/1D, prep + run, 1 core, 5 min + 30 min
   GABLS1/3D, prep_ideal_case, 1 node / 4 cores, 5 min
   GABLS1/3D, mesonh, 4 nodes / 256 cores, 8 h

References
----------------
- :cite:t:`beare_intercomparison_2006`
- :cite:t:`rodier_evaluation_2017`
- Beare, R. J., and M. K. MacVean, 2004: Resolution sensitivity and scaling of large-eddy simulations of the stable boundary layer. Boundary-Layer Meteorology, 112(2), 257-281.
- Cuxart, J., A. A. M. Holtslag, R. J. Beare, E. Bazile, A. Beljaars, A. Cheng, et al., 2006: Single-column model intercomparison for a stably stratified atmospheric boundary layer. Boundary-Layer Meteorology, 118(2), 273-303.
