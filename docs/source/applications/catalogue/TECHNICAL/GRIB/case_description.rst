Initial states from GRIB files (GRIB)
======================================

Case description
----------------
The GRIB cases test PREP_REAL_CASE, the program that interpolates the analyses or forecasts of a large-scale model onto the
Meso-NH grid, for **all the GRIB sources supported by Meso-NH**: ECMWF (operational IFS on model levels, ERA5 on model and
pressure levels), Météo-France (ARPEGE, AROME of different cycles), NOAA (GFS, HRRR) and DWD (ICON-EU and ICON global). For each
source, a single PREP_REAL_CASE is run (no model run) on the same 2.5 km grid over south-eastern France (PGD_FRANCE, 250 km x
250 km), except HRRR which needs a domain over California.

Each new version of a GRIB format or of a model cycle (e.g. AROME cycles 41t1 to 48t1, GRIB1 / GRIB2) can break the decoding: these
cases are the non-regression tests of the GRIB readers, of the vertical interpolation and of the initialization of the surface
fields (soil, sea, TEB).

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/hpc/GRIB

        - :dir:`folder` PGD : common physiographic file PGD_FRANCE (``run_pgd``)
        - :dir:`folder` ARO_41t1, ARO_43t2, ARO_46t1, ARO_48t1, ARP, ERA5, ERA5_hPa, GFS, ICONEU, ICONGLOBAL, IFS, IFS_PY : one PREP_REAL_CASE per source (``run_prep_real_case``, which submits ``run_python``)
        - :dir:`folder` HRRR : its own PGD over San Francisco (``run_pgd``) and PREP_REAL_CASE

   ``run_all_grib`` submits all the PREP_REAL_CASE jobs once the PGD is done. The GRIB files are read from ``$HOME/SAVE/GRIB_KTEST``.

Configuration
----------------
.. csv-table::
   :header: Parameter, Value
   :widths: 30, 30

   Category, Technical case (PREP_REAL_CASE only)
   Horizontal grid, 100 x 100 points (2.5 km) centred on 44.4°N / 6.6°E (PGD_FRANCE ; with TEB)
   Vertical grid, 40 levels (manual grid: 72 m at the ground)
   Equation system, Durran (``CEQNSYS='DUR'``)

Declination
-------------
.. csv-table::
   :header: Configuration, Source, Date of the GRIB file
   :widths: 25, 45, 30

   ARO_41t1, AROME-France analysis (cycle 41t1 ; GRIB2) + surface file, 13 May 2018 00 UTC
   ARO_43t2, AROME-France analysis (cycle 43t2) + surface file, 7 March 2020 12 UTC
   ARO_46t1, AROME-France analysis (cycle 46t1) + surface file, 1 July 2022 00 UTC
   ARO_48t1, AROME-France analysis (cycle 48t1) + surface file, 11 February 2026 00 UTC
   ARP, ARPEGE analysis, 13 May 2018 00 UTC
   ERA5, ERA5 reanalysis on model levels, 13 May 2018 00 UTC
   ERA5_hPa, ERA5 reanalysis on pressure levels, 13 May 2018 00 UTC
   GFS, NOAA GFS analysis (GRIB2), 13 May 2018 00 UTC
   HRRR, NOAA HRRR forecast (GRIB2) on its own domain (100 x 100 ; 2.5 km ; San Francisco), 13 February 2026 00 UTC + 6 h
   ICONEU, DWD ICON-EU analysis, 11 February 2026 00 UTC
   ICONGLOBAL, DWD ICON global (regular lat-lon grid), -
   IFS, ECMWF operational IFS analysis, 13 May 2018 00 UTC
   IFS_PY, ECMWF IFS analysis in a single GRIB file (``EC.AN.20180513.grib``), 13 May 2018

Steps
----------------
.. csv-table::
   :header: Step, Script
   :widths: 30, 30

   PGD (and HRRR/run_pgd), run_pgd
   PREP_REAL_CASE for each source, run_prep_real_case (or run_all_grib)
   Plots for each source, run_python

Specificities
----------------
**Technical specificities**

- GRIB1 and GRIB2 decoding (eccodes) for model levels (hybrid sigma-pressure) and pressure levels
- AROME: the surface fields are read from a separate surface file (``CFILE='INIT_SURF.*'``)
- Same target grid for all the sources, allowing a direct comparison of the initial states

Validation
----------------
The figures (``plot_MNH_PREP.py``) show, for each source, the initialized fields: potential temperature, water vapour, pressure,
sea surface temperature and the surface fields of ISBA (soil temperature and water content, snow), of inland waters and of TEB
(road, roof, wall and building temperatures). They must be physically consistent between sources.

Numerical resources
--------------------
Values of the SBATCH headers (Météo-France Belenos).

.. csv-table::
   :header: Configuration, Step, Resources, Time limit
   :widths: 25, 25, 25, 25

   ARO_*, prep_real_case, 10 nodes / 20 cores, 45 min to 1 h
   ICONGLOBAL, prep_real_case, 2 nodes / 16 cores, 30 min
   ARP / GFS / HRRR, prep_real_case, 1 node / 4 cores, 15 to 30 min
   ERA5 / ERA5_hPa / ICONEU / IFS / IFS_PY, prep_real_case, 1 node / 2 cores, 30 min

References
----------------
- :cite:t:`lac_overview_2018`
