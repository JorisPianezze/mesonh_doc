Mediterranean convective event (FANNY)
=======================================

Case description
----------------
The FANNY case is a 24 h simulation at 2.5 km resolution of a convective event over south-eastern France and the north-western
Mediterranean, starting on 3 September 2008 at 06 UTC, initialized and coupled every 3 h with the AROME analyses. The
configuration (one 625 km x 562 km domain, 40 levels, WENO5 advection, EDKF shallow convection, 1D turbulence) is close to that
of an operational convection-permitting model.

The case is used to evaluate the microphysics schemes on organized deep convection in a realistic environment (precipitation
amounts and location, radar reflectivity): ICE3 with and without the reorganized code (``LRED``), the representation of the
horizontal turbulent fluxes by the Leonard terms, and LIMA with different aerosol initializations and numbers of moments. A
reproducibility test (same run on different numbers of cores) is also provided.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/FANNY

        - :dir:`folder` ICE3, ICE3_LRED, ICE3_LRED_MOENG, LIMA, LIMA_CAMS, LIMA_v222222 : one directory per variant (``run_pgd``, ``run_prep_real_case``, ``run_mesonh``, ``run_diag``)
        - :dir:`folder` REPRO_DEBUG : reproducibility test (``run_mesonh_EXPE1``, ``run_mesonh_EXPE2``, see ``readme``)
        - :dir:`folder` PYTHON : plots

   Each job submits the next one. The AROME GRIB files are read from ``$HOME/SAVE/GRIB_KTEST``.

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Real case
   Grid, conformal projection centred on 43.6°N / 5.3°E
   Horizontal grid, 250 x 225 points (2.5 km: 625 km x 562 km)
   Vertical grid, 40 levels (manual grid: 72 m at the ground)
   Initial / boundary conditions, AROME analyses every 3 h (3 September 2008 06 UTC to 4 September 06 UTC)
   Integration length, 86400 s (24 h)
   Time step, 10 s (ICE3) ; 20 s (ICE3_LRED*) ; 30 s (LIMA_v222222) ; 60 s (LIMA ; LIMA_CAMS)
   Advection, WENO5 + RK53 (momentum) / PPM_01
   Lateral boundary conditions, open
   Turbulence, TKEL 1D (BL89)
   Shallow convection, EDKF
   Cloud scheme, ICE3 or LIMA
   Radiation, ECMW (ECRA for LIMA and LIMA_v222222)
   Deep convection, NONE

Declination
-------------
.. csv-table::
   :header: Configuration, Cloud scheme, Description
   :widths: 25, 15, 60

   FANNY/ICE3, ICE3, ICE3 with the former code (``LRED=F``)
   FANNY/ICE3_LRED, ICE3, ICE3 with the reorganized code (``LRED=T`` ; default)
   FANNY/ICE3_LRED_MOENG, ICE3, as ICE3_LRED + horizontal turbulent fluxes from the Leonard terms (``LLEONARD=T``)
   FANNY/LIMA, LIMA, LIMA with default settings ; ecRad
   FANNY/LIMA_CAMS, LIMA, LIMA with 3 CCN modes (sea salt / ammonium sulfate / SOA) and IFN initialized from CAMS
   FANNY/LIMA_v222222, LIMA, full two-moment LIMA (c r i s g h) with process splitting ; ecRad
   FANNY/REPRO_DEBUG, ICE3, 1 h runs on 200 and 100 cores to check the reproducibility (residual divergence in the listing)

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   PGD, run_pgd
   Initial and coupling files (AROME), run_prep_real_case
   Run, run_mesonh
   Diagnostics, run_diag
   Plots, PYTHON/run_python

Specificities
----------------
**Scientific specificities**

- Organized deep convection over the Mediterranean area in a convection-permitting configuration
- Sensitivity of precipitation to the microphysics (one/two-moment, aerosols) and to the horizontal turbulent fluxes

**Technical specificities**

- Initial and coupling files from AROME GRIB analyses
- Same PGD and initial state for all the variants
- Reproducibility test with different domain decompositions (``REPRO_DEBUG``, to be run one experiment at a time)

Validation
----------------
The figures show, for each variant, the orography, the wind and potential temperature at the first level, the accumulated
precipitation and the simulated radar reflectivity (RARE), to compare the precipitation patterns between the schemes.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   FANNY (each variant), prep_real_case, 1 node / 16 cores, 4 h
   FANNY/ICE3*, mesonh, 20 nodes / 320 cores, 1 h 30 to 2 h 10
   FANNY/LIMA*, mesonh, 10 nodes / 320 cores, 1 h to 4 h
   FANNY/REPRO_DEBUG, mesonh, 200 cores / 100 cores, 20 min each

References
----------------
- :cite:t:`pinty_mixed-phase_1998` (ICE3)
- :cite:t:`vie_lima_2016` (LIMA)
- :cite:t:`pergaud_parameterization_2009` (EDKF)
