Fog over the Paris area (FOG_3D)
=================================

Case description
----------------
The FOG_3D case simulates a fog event over the Paris area (Île-de-France) during the night of 27 to 28 February 2009, at 500 m
resolution over 150 km x 150 km, with a very fine vertical grid near the ground (first level below 1 m). The model is
initialized at 18 UTC and coupled every 3 h with the AROME analyses, and run for 12 h in two segments.

It is the 3D real counterpart of FOG_1D: the spatial heterogeneity of the surface (urban area of Paris, forests, rivers,
orography of the valleys) controls where and when the fog forms. The case evaluates the fog forecast at the airports and
stations of the region (Roissy, Orly, Le Bourget, Pontoise, Melun, Creil, Beauvais...) with one-moment (ICE3) and two-moment
(LIMA) microphysics.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/FOG_3D

        - :dir:`folder` ICE3, LIMA_ECRAD, LIMA_v22222 : one directory per variant (``run_pgd``, ``run_prep_real_case``, ``run_mesonh1``, ``run_mesonh2``)
        - :dir:`folder` PYTHON : plots

   Each job submits the next one.

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Real case
   Grid, conformal projection centred on 49.01°N / 2.33°E
   Horizontal grid, 300 x 300 points (500 m: 150 km x 150 km)
   Vertical grid, 34 levels (manual grid): first interfaces at 0.25 m and 1.1 m ; 1000 m at the top (5.4 km)
   Initial / boundary conditions, AROME analyses every 3 h (27 February 2009 18 UTC to 28 February 06 UTC)
   Integration length, 2 x 21600 s (12 h in two segments)
   Time step, 4 s
   Advection, CEN4TH + RKC4 (momentum) / PPM_01
   Lateral boundary conditions, open
   Turbulence, TKEL 1D (BL89)
   Cloud scheme, ICE3 or LIMA
   Radiation, ECMW (ICE3) / ECRA (LIMA)
   Deep / shallow convection, NONE
   Surface, SURFEX (ISBA ; TEB ; sea and inland waters)

Declination
-------------
.. csv-table::
   :header: Configuration, Cloud scheme, Radiation, Description
   :widths: 25, 15, 15, 45

   FOG_3D/ICE3, ICE3, ECMW, one-moment microphysics
   FOG_3D/LIMA_ECRAD, LIMA, ECRA, two-moment LIMA (default moments)
   FOG_3D/LIMA_v22222, LIMA, ECRA, LIMA with two moments for all the species

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   PGD, run_pgd
   Initial and coupling files, run_prep_real_case
   First / second segment, run_mesonh1 / run_mesonh2
   Plots, PYTHON/run_python

Specificities
----------------
**Scientific specificities**

- Radiation fog over a heterogeneous surface including a large urban area
- Sensitivity of the fog to the microphysics (droplet number) and radiation schemes

**Technical specificities**

- Very fine vertical resolution near the ground in a real case (manual vertical grid)
- AROME initial and coupling files
- 12 h simulation in two restarted segments

Validation
----------------
The figures show maps of cloud fraction and cloud water at the lowest levels (fog extent) and time series of cloud water and wind
at the stations of the region (Roissy, Orly, Le Bourget, Pontoise, Melun, Creil, Beauvais, Montsouris), to compare the onset
and the extent of the fog between the schemes.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   FOG_3D (each variant), prep_real_case, 20 nodes / 200 cores, 4 h
   FOG_3D (each variant), mesonh (each segment), 20 nodes / 200 cores, 4 h

References
----------------
- :cite:t:`vie_lima_2016` (LIMA)
- :cite:t:`masson_physically-based_2000` (TEB)
