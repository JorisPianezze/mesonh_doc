Oceanic deep convection LES (OCEAN_LES)
========================================

Case description
----------------
Meso-NH can be run as an **oceanic LES model** (``LOCEAN=T``): the same dynamical core solves the Boussinesq equations for the
ocean, with temperature and salinity as thermodynamic variables and an equation of state for sea water
(:cite:t:`redelsperger2026`). The OCEAN_LES case simulates an idealized open-ocean deep convection event: an ocean initially at
rest and stratified (surface temperature 283.5 K, salinity 32.6 psu) is cooled at the surface over a circular patch of 4 km
radius (``LDEEPOC=T`` in ``NAM_FRC``). The cooling triggers convective plumes that deepen the mixed layer under the patch.

The case first runs a 125 m LES over 16 km x 16 km and 2 km depth, then a 12.5 m son domain is spawned in the convective area and
the two domains are run together. It is the only catalogue case for the ocean configuration of Meso-NH and for grid nesting in
the ocean.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/OCEAN_LES

        - :dir:`folder` 001_prep_ideal_case : PRE_IDEA1.nam.src
        - :dir:`folder` 002_run1 : one-domain run (EXSEG1.nam.src)
        - :dir:`folder` 003_spawn1 : SPAWNING of the 12.5 m domain (SPAWN1.nam.src)
        - :dir:`folder` 004_run2 : two-domain run (EXSEG1.nam.src, EXSEG2.nam.src)
        - :dir:`folder` 005_python : plots

   All the steps are chained in a single job: ``run_all`` (or ``make``).

Configuration
----------------
.. csv-table::
   :header: Parameter, Domain 1, Domain 2
   :widths: 30, 30, 30

   Horizontal grid, 128 x 128 (125 m: 16 km x 16 km), 320 x 240 (12.5 m ; ratio 10)
   Vertical grid, 100 levels with constant 20 m spacing (2 km), same
   Initial state, ocean sounding (``CIDEAL='RSOU'`` with ``'IDEALOCE'``) + random perturbation, spawned from domain 1
   Integration length, 3600 s (run 1) then 21600 s (two-domain run), 21600 s
   Time step, 30 s (run 1) / 10 s (run 2), 5 s
   Advection, CEN4TH + RKC4, CEN4TH + RKC4
   Lateral boundary conditions, cyclic, open
   Equation system, Boussinesq anelastic (``CEQNSYS='LHE'``) with ``LOCEAN=T``, same
   Coriolis force, enabled (50°N), enabled
   Turbulence, TKEL 1D (DELT), TKEL 3D (DELT)
   Cloud scheme / Convection / Radiation, NONE, NONE
   Surface forcing, cooling over a circular patch (``LDEEPOC``: centre at 8 km x 8 km ; radius 4 km), same

Steps
----------------
.. csv-table::
   :header: Step, Description
   :widths: 30, 50

   001_prep_ideal_case, PREP_IDEAL_CASE in ocean mode
   002_run1, one-domain run (1 h)
   003_spawn1, SPAWNING of the 12.5 m domain
   004_run2, two-domain run (6 h)
   005_python, plots

Specificities
----------------
**Scientific specificities**

- Open-ocean deep convection under a localized surface cooling, rotating frame (f-plane at 50°N)
- Convective plumes, mixed-layer deepening and lateral restratification around the patch

**Technical specificities**

- Ocean mode of Meso-NH (``LOCEAN=T`` in PREP_IDEAL_CASE, MESONH and SPAWNING), sea-water equation of state
- Grid nesting with a refinement ratio of 10 in the ocean
- All the steps in a single job (``run_all``)

Validation
----------------
The figures (``plot_OCEAN.py``) show, for both domains, cross-sections of the vertical velocity, of the subgrid TKE and of the
temperature: the depth of the convective plumes and the structure of the plumes in the 12.5 m domain.

Numerical resources
--------------------
Values of the SBATCH header of ``run_all`` (Météo-France Belenos): 1 node / 128 cores, 2 h for all the steps.

References
----------------
- :cite:t:`redelsperger2026`
