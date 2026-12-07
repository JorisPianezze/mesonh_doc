Electrified multicell storm (STERAO)
=====================================

Case description
----------------
The STERAO case simulates the multicell thunderstorm observed on 10 July 1996 over the High Plains (north-eastern Colorado)
during the STERAO-A field experiment (Stratospheric-Tropospheric Experiment: Radiation, Aerosols and Ozone). The storm is
initialized from the sounding of 10 July 1996 at 23 UTC (ground at 1500 m above sea level, 850 hPa) and triggered by a warm
bubble (+3 K centered at 3000 m, radii 10 km x 10 km x 1.5 km).

This well-observed storm (radar, lightning detection, aircraft) is the reference Meso-NH case for the **electrical scheme**
(cloud electrification, charge separation, lightning flashes; :cite:t:`barthe_cells_2012`). It complements the idealized KW78
storm with a real environment and a longer (3 h) simulation in which several cells develop.

.. warning::

   This case needs a ``make user`` compilation (``VER_USER=STERAO``) with the routine ``set_perturb.f90`` provided in
   ``STERAO/SOURCES``.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/STERAO

        - :dir:`folder` RUN : PRE_IDEA1.nam, EXSEG1.nam (``run_prep_ideal`` then ``run_mesonh``)
        - :dir:`folder` PYTHON : plotting script (``run_python``)
        - :dir:`folder` SOURCES : user routine

   ``run_prep_ideal`` submits ``run_mesonh``.

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Idealized (applicative) case
   Dynamics, 3D anelastic (``CEQNSYS='LHE'``)
   Horizontal grid, 160 x 160 points (1 km: 160 km x 160 km)
   Vertical grid, 50 levels (manual grid) from the ground (1500 m ASL) to 23 km
   Initial state, sounding of 10 July 1996 23 UTC (``CIDEAL='RSOU'``) + thermal bubble of 3 K
   Integration length, 10800 s (3 h)
   Time step, 2.5 s
   Advection, CEN4TH + leapfrog (momentum) / PPM_01 (meteorological variables and scalars)
   Lateral boundary conditions, open
   Coriolis force, disabled
   Turbulence, TKEL 3D (DELT mixing length)
   Cloud scheme, ICE3 (``LRED=T``)
   Electrical scheme, ELE4 with geometric flash parameterization (``LFLASH_GEOM=T``)
   Deep convection / Shallow convection / Radiation, NONE

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   RUN (prep_ideal), run_prep_ideal
   RUN (mesonh), run_mesonh
   PYTHON, run_python

Specificities
----------------
**Scientific specificities**

- Multicell storm in a continental High Plains environment
- Non-inductive charging (Takahashi; inductive charging disabled, ``LINDUCTIVE=F``), transport of charges by the hydrometeors and ions
- Lightning flashes (intra-cloud and cloud-to-ground) triggered when the electric field exceeds a threshold

**Technical specificities**

- Electrical scheme ``CELEC='ELE4'`` (``NAM_ELEC``) coupled to ICE3 with ``LRED=T``
- Explicit electric field computation (``LELEC_FIELD=T``) and geometric flash propagation (``LFLASH_GEOM=T``)
- Thermal perturbation defined in ``NAM_PERT_PRE`` and user routine ``set_perturb.f90``

Validation
----------------
The figures show the accumulated and instantaneous precipitation, the hydrometeor mixing ratios, the charge densities carried by
each hydrometeor (QCELEC, QRELEC, QIELEC, QSELEC, QGELEC) and by the ions, the electric field (components and modulus), the
charge separation rates of the non-inductive processes and the cloud-to-ground flashes. The charge structure (tripole) and the
flash rate can be compared with the published simulations of this storm.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos, 128 cores per node).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   STERAO, prep_ideal, 1 node / 16 cores, 1 h
   STERAO, mesonh, 4 nodes / 192 cores, 4 h

References
----------------
- :cite:t:`barthe_cells_2012`
- Skamarock, W. C., et al., 2000: Numerical simulations of the July 10 Stratospheric-Tropospheric Experiment: Radiation, Aerosols, and Ozone/Deep Convection Experiment convective system: Kinematics and transport. Journal of Geophysical Research, 105(D15), 19973-19990.
