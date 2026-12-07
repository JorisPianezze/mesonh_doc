IBM: generic urban block (IBM-ICIF_OBJ)
========================================

Case description
----------------
The Immersed Boundary Method (IBM) of Meso-NH represents obstacles (buildings, walls, objects) inside a flat Cartesian grid:
the obstacles are described by a level-set function computed by PREP_IDEAL_CASE or PREP_REAL_CASE (``NAM_IBM_LSF``) and the
boundary conditions at their surfaces are imposed through ghost-cell forcing (``NAM_IBM_PARAMn``). It allows LES of the flow
around sharp obstacles at metric or sub-metric resolution without a terrain-following coordinate.

The IBM-ICIF_OBJ case simulates the flow over an idealized urban district of the "ICIF" type (*Immeubles Continus sur Îlots
Fermés*: continuous buildings around closed blocks) at 1 m resolution. Contrary to the other IBM cases, where the obstacles are
parallelepipeds or ellipsoids listed in a namelist, the geometry is read from a 3D surface mesh in Wavefront OBJ format
(``CIBM_TYPE='GENE'``, file ``ibm_gene.obj``). It therefore tests the **generic obstacle** option, which allows any
building geometry (e.g. from a city database) to be used.

.. warning::

   The IBM cases need a ``make user`` compilation (``VER_USER=IBM``) with the routines provided in ``hpc/IBM/SOURCES``
   (``mode_sbl_depth.f90``, ``mode_tke_eps_sources.f90``); the script ``integration_cases/tools/set_profile_user.sh`` creates
   the corresponding profile.

   The geometry file ``ibm_gene.obj`` is not provided in the repository: ``run_prep_ideal_case`` links it from
   ``~/SAVE/GRIB_KTEST``.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/IBM/ICIF_OBJ

        - :dir:`folder` 001_prep_ideal_zchange1 : PRE_IDEA1.nam (``run_prep_ideal_case``, which submits the run)
        - :dir:`folder` 002_mesonh : run (``run_mesonh``)
        - :dir:`folder` 003_python : plots (``run_python``)

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Idealized (applicative) case
   Horizontal grid, 1200 x 1200 points (1 m: 1.2 km x 1.2 km)
   Vertical grid, 150 levels with constant 1 m spacing
   Obstacles, generic geometry read from an OBJ file (``CIBM_TYPE='GENE'``) ; level-set smoothed (``NIBM_SMOOTH=10``)
   Initial state, constant profiles (``CIDEAL='CSTN'``)
   Integration length, 100 s
   Time step, 0.04 s
   Advection, WENO5 + RK53 (momentum) / PPM_01 ; ``CIBM_ADV='LOWORD'``
   Lateral boundary conditions, open
   Turbulence, TKEL 3D (DEAR mixing length)
   Cloud scheme / Convection / Radiation, NONE
   Surface, SURFEX with prescribed fluxes and roughness (``NAM_IDEAL_FLUX``)

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_prep_ideal_zchange1, run_prep_ideal_case
   002_mesonh, run_mesonh
   003_python, run_python

Specificities
----------------
**Scientific specificities**

- Flow in and above an urban canopy made of closed building blocks (street canyons, courtyards)

**Technical specificities**

- Generic obstacle geometry from an OBJ file (``ibm_gene.obj``) instead of analytical shapes
- Large grid (2.2 x 10\ :sup:`8` points) at 1 m resolution
- Short run (100 s) used as a non-regression test

Validation
----------------
The figures (``plot_ICIF_OBJ.py``) show a vertical profile of the wind speed (with a fit of the logarithmic profile above the
canopy) and a bird's-eye view of the wind speed field around the buildings.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos, 128 cores per node).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   IBM/ICIF_OBJ, 001_prep_ideal_zchange1, 4 nodes / 256 cores, 2 h
   IBM/ICIF_OBJ, 002_mesonh, 15 nodes / 1600 cores, 18 h

References
----------------
- Auguste, F., G. Réa, R. Paoli, C. Lac, V. Masson, and D. Cariolle, 2019: Implementation of an immersed boundary method in the Meso-NH v5.2 model: applications to an idealized urban environment. Geoscientific Model Development, 12, 2607-2633.
- Auguste, F., C. Lac, V. Masson, and D. Cariolle, 2020: Large-eddy simulations with an immersed boundary method: Pollutant dispersion over urban terrain. Atmosphere, 11, 113.
