Chemistry over North America (ICART2M)
=======================================

Case description
----------------
The ICART2M case simulates the gaseous chemistry over the Great Lakes region (North America) on 10 August 2004, during the
ICARTT field campaign (International Consortium for Atmospheric Research on Transport and Transformation, summer 2004). It is
the two-domain version (2M: two models) of the historical KTEST ``009_ICARTT``: a 15 km domain is run alone for 3 h, then a
2.5 km domain is spawned and the two domains are run together for 3 more hours with one-way nesting.

The case tests the on-line chemistry (ReLACS mechanism, chemical initial state from the MOCAGE CTM) with convective transport
and scavenging of the chemical species, on a chain that includes a restart and a spawning in the middle of the simulation.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/ICART2M

        - :dir:`folder` 001_pgd1, 002_pgd2, 003_nest : physiographic files
        - :dir:`folder` 004_preal1_12, 005_preal1_18 : initial and coupling files of domain 1 (ECMWF + MOCAGE: PRE_MOC1.nam)
        - :dir:`folder` 006_mesonh1 : first 3 h on domain 1
        - :dir:`folder` 007_spawn, 008_preal2 : SPAWNING and PREP_REAL_CASE of domain 2 at 15 UTC
        - :dir:`folder` 009_mesonh2 : two-domain restart (3 h)
        - :dir:`folder` 010_diag, 011_ncl : diagnostics and NCL plots

   Each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, Domain 1, Domain 2
   :widths: 30, 30, 30

   Grid, polar stereographic projection centred on 42°N / 86°W, same
   Horizontal grid, 30 x 30 (15 km: 450 km x 450 km), 60 x 60 (2.5 km ; ratio 6)
   Vertical grid, 60 levels: 60 m at the ground stretched to 650 m, same
   Initial / boundary conditions, ECMWF operational (10 August 2004 12 and 18 UTC) + MOCAGE, domain 1 (one-way nesting)
   Integration length, 10800 s (12-15 UTC) + 10800 s (15-18 UTC), 10800 s (15-18 UTC)
   Time step, 120 s, 30 s
   Advection (meteorological variables and scalars), PPM_01, PPM_01
   Turbulence, TKEL 1D (BL89), TKEL 1D (BL89)
   Shallow / deep convection, EDKF / KAFR, EDKF / NONE
   Cloud scheme, ICE3, ICE3
   Radiation, ECMW, ECMW
   Chemistry, ReLACS (``ReLACS_poet.nam``), same

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_pgd1 / 002_pgd2 / 003_nest, run_prep_pgd1_xyz / run_prep_pgd2_xyz / run_prep_nest_xyz
   004_preal1_12 / 005_preal1_18, run_preal1_12_xyz / run_preal1_18_xyz
   006_mesonh1, run_mesonh1
   007_spawn / 008_preal2, run_spawning / run_preal2_xyz
   009_mesonh2, run_mesonh2_xyz
   010_diag / 011_ncl, run_diag_xyz / run_ncl

Specificities
----------------
**Scientific specificities**

- Summer photochemistry and transport of pollutants over the Great Lakes area
- Convective transport and scavenging of the chemical species (KAFR on domain 1)

**Technical specificities**

- Chemical initial state from MOCAGE (``PRE_MOC1.nam``)
- One-way nesting (``XWAY(2)=1``, ``NDTRATIO(2)=4``) with a child domain spawned during the simulation, then restart
- Plots with NCL

Validation
----------------
The NCL script (``plot_ICARTT.ncl``) plots maps of meteorological fields and of the ozone concentration on both domains.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   ICART2M, PGD, 1 core, 45 min each
   ICART2M, prep_real_case, 1 node / 4 cores, 15 to 45 min
   ICART2M, mesonh1 / mesonh2, 1 node / 4 cores, 1 h / 6 h

References
----------------
- :cite:t:`tulet_description_2003`
- :cite:t:`crassier_development_2000` (ReLACS)
