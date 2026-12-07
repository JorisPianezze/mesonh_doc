Lightning NOx over Brazil (TROCCINOX)
======================================

Case description
----------------
The TROCCINOX case simulates deep convection over southern Brazil and the production of nitrogen oxides by lightning (LNO\ :sub:`x`)
on 4 February 2005, during the TROCCINOX campaign (Tropical Convection, Cirrus and Nitrogen Oxides Experiment). A large domain
(3000 km x 3000 km at 30 km resolution) is initialized and coupled every 6 h with the ECMWF analyses and run for 24 h.

At this resolution, convection is parameterized: the lightning flash rate and the associated NO\ :sub:`x` production are
computed inside the deep convection scheme (``LCH_CONV_LINOX=T``) from the properties of the parameterized updrafts, and the NO\ :sub:`x`
is transported as a passive tracer (:cite:t:`mari_regional_2006`). Lagrangian tracers (``LLG=T``) are also activated to track the
origin of the air masses.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/TROCCINOX

        - :dir:`folder` RUN : all the namelists and scripts (``run_pgd``, ``run_prep_real_case``, ``run_mesonh``, ``run_diag``)
        - :dir:`folder` PYTHON : plots

   Each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Real case
   Grid, Mercator projection centred on 22.3°S / 49°W
   Horizontal grid, 100 x 100 points (30 km: 3000 km x 3000 km)
   Vertical grid, 70 levels: 40 m at the ground stretched to 600 m
   Initial / boundary conditions, ECMWF analyses every 6 h (4 February 2005 00 UTC to 5 February 00 UTC)
   Integration length, 86400 s (24 h)
   Time step, 60 s
   Advection, CEN4TH + RKC4 (momentum) / PPM_01
   Lateral boundary conditions, open
   Turbulence, TKEL 1D (BL89)
   Deep convection, KAFR with lightning NOx production
   Shallow convection, NONE
   Cloud scheme, ICE3
   Radiation, ECMW
   Tracers, LNOx (convective scheme) + Lagrangian tracers (``CINIT_LG='BACKUP'``)

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   PGD, run_pgd
   Initial and coupling files, run_prep_real_case
   Run, run_mesonh
   Diagnostics, run_diag
   Plots, PYTHON/run_python

Specificities
----------------
**Scientific specificities**

- Tropical continental deep convection over South America
- Parameterized lightning flash rate (intra-cloud and cloud-to-ground) and NO\ :sub:`x` production in the convective scheme

**Technical specificities**

- ``LCH_CONV_LINOX=T`` without the full chemistry (``LUSECHEM=F``)
- Lagrangian tracers initialized at the start (``LLG=T``, ``LINIT_LG=T``)

Validation
----------------
The figures show the total number of intra-cloud flashes (IC_TOTAL_NB) and the LNOx concentration (LINOX) on pressure levels,
to be compared with the lightning observations and with :cite:t:`mari_regional_2006`.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   TROCCINOX, prep_real_case, 2 nodes / 64 cores, 4 h
   TROCCINOX, mesonh, 1 node / 128 cores, 4 h

References
----------------
- :cite:t:`mari_regional_2006`
- :cite:t:`bechtold_massflux_2001` (KAFR)
