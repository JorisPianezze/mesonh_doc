1D radiation fog (FOG_1D)
==========================

Case description
----------------
The FOG_1D case simulates the formation and development of a radiation fog in a single column over a grass-covered surface,
near Paris (49.01°N, 2.53°E). The column is initialized in the evening (18 UTC) from a sounding and integrated for 18 h, so that
the nocturnal radiative cooling of the surface leads to the formation of fog, which then develops vertically and dissipates
after sunrise.

Fog is a thin cloud in contact with the ground, whose life cycle depends on the subtle balance between radiative cooling,
turbulent mixing, droplet sedimentation/deposition and the surface energy budget. The case is used to evaluate the coupling
between the land surface (ISBA), the 1D turbulence scheme, the radiation schemes (ECMWF vs ecRad) and the microphysics schemes
(one-moment ICE3 vs two-moment LIMA with explicit aerosols) in this stable, cloudy regime. Its 3D counterpart on a real case is
FOG_3D.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/FOG_1D

        - :dir:`folder` ICE3, ICE3_ECRAD, LIMA, LIMA_ECRAD : one directory per variant, each with 001_prep_ideal, 002_mesonh, 003_python

   The different steps must be performed in the order indicated by the directory numbers (``make`` in each variant).

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Idealized (applicative) case
   Dynamics, single column (1 x 1 point)
   Vertical grid, 40 levels stretched (20 %) from the ground
   Initial state, sounding (``CIDEAL='RSOU'``) at 18 UTC
   Integration length, 64800 s (18 h)
   Time step, 3 s
   Advection, CEN4TH + RKC4 (momentum) / PPM_01
   Pressure solver, RICHA
   Lateral boundary conditions, cyclic
   Coriolis force, enabled
   Large-scale forcing, geostrophic wind (``LGEOST_UV_FRC``)
   Turbulence, TKEL 1D (BL89 mixing length)
   Cloud scheme, ICE3 or LIMA
   Radiation, ECMW or ECRA
   Surface, ISBA (uniform grass cover: ``XUNIF_COVER(182)=1``)
   Deep convection / Shallow convection, NONE

Declination
-------------
.. csv-table::
   :header: Configuration, Cloud scheme, Radiation, Cloud optical properties
   :widths: 25, 25, 25, 25

   FOG_1D/ICE3, ICE3, ECMW, SAVI (LW) / FOUQ (SW)
   FOG_1D/ICE3_ECRAD, ICE3, ECRA, SAVI (LW) / FOUQ (SW)
   FOG_1D/LIMA, LIMA, ECMW, MALA ; two-moment effective radius ; explicit aerosol optical properties
   FOG_1D/LIMA_ECRAD, LIMA, ECRA, MALA ; two-moment effective radius ; explicit aerosol optical properties

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   001_prep_ideal, run_prep_ideal_case_xyz
   002_mesonh, run_mesonh_xyz
   003_python, run_python

Specificities
----------------
**Scientific specificities**

- Radiation fog: formation by nocturnal radiative cooling, vertical development and dissipation after sunrise
- Surface energy budget computed by ISBA (soil texture and vegetation prescribed)
- One-moment (ICE3) vs two-moment microphysics with CCN activation (LIMA)

**Technical specificities**

- Single column with fine vertical resolution near the ground
- Same initial state for the four variants
- LES-type diagnostics (``LLES_MEAN``) and budgets used by the plots

Validation
----------------
The figures show the time-height evolution of the horizontally averaged potential temperature, water vapour, cloud water (fog)
and rain mixing ratios.
They are used to check the onset time, depth and dissipation of the fog and the sensitivity to the radiation and microphysics
schemes.

Numerical resources
--------------------
1 core, a few minutes per variant (local case).

References
----------------
- :cite:t:`noilhan_simple_1989` (ISBA)
- :cite:t:`vie_lima_2016` (LIMA)
