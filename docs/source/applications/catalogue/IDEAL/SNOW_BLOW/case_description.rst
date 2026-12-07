Blowing snow (BLOWSNOW_c1b1D and SNOW_BLOW)
============================================

Case description
----------------
These cases test the **blowing snow scheme** of Meso-NH (``LBLOWSNOW=T``) coupled with the detailed snowpack model Crocus of
SURFEX (Vionnet et al., 2014). Snow particles are eroded from the snowpack when the wind exceeds a threshold that depends on the
snow surface properties, transported in saltation and suspension (two-moment scheme for the blowing snow particles), sedimented
and possibly sublimated, the snowpack being updated accordingly. Both cases are located at the Col du Lac Blanc (French Alps,
2720 m), an experimental site dedicated to the study of wind-induced snow transport.

- **BLOWSNOW_c1b1D** (local): single column for the blowing snow event of 23 February 2011, run for six wind speeds
  (11 to 16 m s\ :sup:`-1`); the simulated snow fluxes are compared with the measurements of the snow particle counters (SPC)
  of the site.
- **SNOW_BLOW** (HPC): 3D simulation at 50 m resolution over the real orography around the Col du Lac Blanc (3 km x 3 km) for
  the event of 18 March 2011, with snow sublimation and the canopy (surface boundary layer) scheme, driven at the lateral
  boundaries by hourly profiles.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/BLOWSNOW_c1b1D

        - :dir:`folder` 001_prep_ideal : initial state ; one namelist per wind speed (PRE_IDEA1.nam_CLBSPC_U11 to _U16) and README.namelist
        - :dir:`folder` 002_mesonh : run (EXSEG1_CLB_1D.nam)
        - :dir:`folder` 003_diag : diagnostics
        - :dir:`folder` 006_plotresults : comparison with the SPC observations (R scripts, ``run_plotresults``)

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/SNOW_BLOW

        - :dir:`folder` RUN : PGD, initial and coupling files (``run_pgd``, ``run_prep_ideal_case``) and run (``run_mesonh``)
        - :dir:`folder` PYTHON : plots (``run_python``)

   The local case is run with ``make``; on the cluster, each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, BLOWSNOW_c1b1D (local), SNOW_BLOW (HPC)
   :widths: 30, 30, 30

   Horizontal grid, 1 x 1 (single column), 60 x 60 (50 m: 3 km x 3 km) on a conformal projection
   Vertical grid, 70 levels: 6 m at the ground stretched (15 %) to 1000 m, 70 levels: 10 m at the ground stretched (15 %) to 1000 m
   Orography, flat, real (PREP_PGD)
   Initial state, sounding of 23 February 2011 (``CIDEAL='RSOU'``) with large-scale forcing, soundings of 18 March 2011 01 to 04 UTC (initial and 3 coupling files)
   Integration length, 1200 s (20 min), 10800 s (3 h)
   Time step, 0.5 s, 1.5 s
   Advection, WENO5 + RK53, WENO5 + RK53 (momentum) / PPM_01
   Lateral boundary conditions, cyclic, open
   Turbulence, TKEL 1D (BL89), TKEL 3D (DEAR)
   Cloud scheme, NONE, ICE3
   Radiation, NONE, FIXE
   Surface, ISBA + Crocus (20 snow layers) + canopy scheme, same
   Blowing snow, no sublimation (``LSNOWSUBL=F``), with sublimation (``LSNOWSUBL=T``) and canopy diagnostics

Declination
-------------
.. csv-table::
   :header: Configuration, Description
   :widths: 30, 50

   BLOWSNOW_c1b1D (PRE_IDEA1.nam_CLBSPC_U11 ... _U16), single column with a wind speed of 11 to 16 m/s (U16 by default)
   SNOW_BLOW, 3D simulation over real orography with uniform initial snowpack (PRE_IDEA1_0100_UnifSnw.nam) and hourly coupling files (PRE_IDEA1_0200/0300/0400.nam)

Steps
----------------
.. csv-table::
   :header: Step, Script (local / hpc)
   :widths: 30, 30

   PGD (hpc), run_pgd
   prep_ideal, run_prep_ideal_case_xyz / run_prep_ideal_case
   mesonh, run_mesonh_xyz / run_mesonh
   diag (local), run_diag_xyz
   plots, run_plotresults / run_python

Specificities
----------------
**Scientific specificities**

- Erosion, saltation, suspension, sedimentation and sublimation of blowing snow, coupled with the evolution of the snowpack
- Sensitivity of the transport to the wind speed (local case)
- Wind-induced snow redistribution over complex terrain (HPC case)

**Technical specificities**

- ``NAM_BLOWSNOW`` / ``NAM_BLOWSNOWn`` in the model, Crocus snowpack (``CSNOW='CRO'``) and canopy scheme (``LISBA_CANOPY=T``) in SURFEX
- Snow transport options ``CSNOW_SALT='TSOR'``, ``CSNOW_SEDIM='TABC'``
- HPC: PREP_IDEAL_CASE on a real PGD (``LCARTESIAN=F``) and coupling files prepared by PREP_IDEAL_CASE (``CCPLFILE``)

Validation
----------------
- BLOWSNOW_c1b1D: simulated snow mass fluxes and concentrations compared with the SPC measurements of 23 February 2011
  (``flux_spc_2011023.csv``) for the different wind speeds.
- SNOW_BLOW: maps of the blowing snow mixing ratio and of the snow depth changes (erosion / deposition) over the domain
  (``trace_snow.py``).

Numerical resources
--------------------
.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   BLOWSNOW_c1b1D, all steps, 1 core, a few minutes
   SNOW_BLOW, prep_ideal_case, 1 node / 4 cores, 1 h
   SNOW_BLOW, mesonh, 1 node / 128 cores, 2 h 30

References
----------------
- Vionnet, V., E. Martin, V. Masson, G. Guyomarc'h, F. Naaim-Bouvet, A. Prokop, Y. Durand, and C. Lac, 2014: Simulation of wind-induced snow transport and sublimation in alpine terrain using a fully coupled snowpack/atmosphere model. The Cryosphere, 8, 395-415.
