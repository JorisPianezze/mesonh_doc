.. _release_note_575_602:

MNH-V5-7-5 and MNH-V6-0-2
============================================================================

Release date : 15/12/2026

In short
----------------------------------------------------------------------------

* Many bugs fixed, mostly in **turbulence recycling**, **open lateral boundaries**, **grid
  nesting**, **LIMA**, **urban surfaces (TEB)** and **wind turbines**.
* **Restarts** are now exactly reproducible in several cases where they were not.
* A few situations that crashed (or computed nonsense silently) now work or stop with a clear
  message.

Do I need to do anything?
----------------------------------------------------------------------------

Only if you are in one of these situations.

Restart a simulation with **turbulence recycling** (``LRECYCL``) from a file written by an older version
   Not possible anymore: restart from the beginning of the simulation with the new version.

Use **molecular viscosity** on temperature, moisture or scalars (``LVISC_TH``, ``LVISC_R``, ``LVISC_SV``)
   Give a Prandtl number in ``NAM_VISC``. The model now stops if it is missing; it divided by zero
   before.

Give ``CINIFILEPGD`` in your namelist after a **spawning**
   Nothing, but check it is the right file: it is now really used (it was silently ignored before).

(6.0.2) Use **LIMA** with ``LACTIT`` without radiation, or ``LDEPOC`` without ``LSEDC``
   Nothing: the inconsistent option is corrected automatically and a message is printed in the
   output listing.

Fixes
----------------------------------------------------------------------------

The version(s) in which each fix is available is given at the end of the item. When a version is
not mentioned, the bug did not exist in it.

Turbulence & LES
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Turbulence recycling (``LRECYCL``): wrong or crashing in several cases (more than one halo point,
  parallel runs, restarts). Fixed in 5.7.5 and 6.0.2.
* Leonard terms (``LLEONARD``): gradients in the y direction computed with the x grid spacing.
  Fixed in 5.7.5 and 6.0.2.
* Mixing length ``CTURBLEN='DELT'`` or ``'DEAR'`` with ``LRMC01``: mesh size not updated at the
  domain border. Fixed in 5.7.5 and 6.0.2.
* Molecular viscosity (``LVISC``) on several processes: results depended on the number of
  processes. Fixed in 5.7.5 and 6.0.2.

Boundaries and pressure solver
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Open lateral boundaries with more than one halo point (``JPHEXT>1``): velocity outside the domain
  never set and growing without bound. Fixed in 5.7.5 and 6.0.2.
* Pressure solver ``CPRESOPT='ZRESI'`` with an open boundary: results depended on the number of
  processes. Fixed in 5.7.5 and 6.0.2.
* The default pressure solver on several processes (some domain sizes): results depended on the
  number of processes. Fixed in 6.0.2 only.

Initial perturbations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* White-noise perturbations (``NAM_PERT_PRE``, ``CPERT_KIND='WH'`` or ``'WW'``): perturbation put on
  the wrong field at the boundaries, or written outside the domain. Fixed in 5.7.5 and 6.0.2.

Grid nesting
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Several nested models with passive scalars, chemistry, aerosols…: some scalars were not
  exchanged between the models. Fixed in 5.7.5 and 6.0.2.
* Nested models with different microphysics settings: wrong hydrometeors used in the exchange
  between models. Fixed in 5.7.5 and 6.0.2.

Microphysics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* LIMA with only rain, snow, graupel or hail switched on: some species were not taken into account.
  Fixed in 5.7.5 and 6.0.2.
* LIMA with ``LKHKO``: wrong rain evaporation. Fixed in 6.0.2 (still pending in 5.7.5).
* LIMA (6.0): several small inconsistencies corrected. Fixed in 6.0.2 only.
* Chemistry/aerosols: sedimentation velocity of aerosols (ORILAM): wrong temperature used. Fixed in
  6.0.2 only.

Surface
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Urban scheme TEB with street trees and/or SPARTACUS: wrong tree parameters used, or crash. Fixed
  in 5.7.5 and 6.0.2.
* Idealised surface fluxes with grid nesting: only the first model was initialised. Fixed in 5.7.5
  and 6.0.2.

Wind turbines and fire
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Wind turbines (``LMAIN_EOL``) with mean fields: first averaging period wrong; time series one step
  too short. Fixed in 6.0.2 only.
* Fire model Blaze: edge of the fire front computed from uninitialised values; fuel map read errors
  ignored. Fixed in 5.7.5 and 6.0.2.

Restarts
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Restart with a TKE turbulence scheme and ``LSPLIT_CFL=.FALSE.``: restart not identical to an
  uninterrupted run. Fixed in 5.7.5 and 6.0.2.
* Restart with snow on vegetation or C2R2: some fields were lost at restart. Fixed in 5.7.5 and
  6.0.2.

Diagnostics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* Mean fields (``LMEAN_FIELD``) in a dry run, or with zero wind: crash or wrong mean values.
  Fixed in 5.7.5 and 6.0.2.
* Budgets with ``LTURB_PRECIP``: crash or wrong turbulence terms for the precipitating species.
  Fixed in 5.7.5 and 6.0.2.
* Accumulated droplet deposition (``ACDEP``) with LIMA: never accumulated. Fixed in 5.7.5 and 6.0.2.
* Radiation diagnostic ``RADEFF`` (ecRad): uninitialised values. Fixed in 6.0.2 only.

Crashes fixed
----------------------------------------------------------------------------

* prepare a real case (``PREP_REAL_CASE``) from a dry Meso-NH file, from a spawned file on several
  processes, or from a Cartesian domain;
* run 1D or 2D idealised cases (wrong grid coordinates in the physiographic file);
* couple with ForeFire on a Cartesian domain, or from a long installation path;
* use more than one snow layer, or TEB gardens/green roofs, in a DEBUG build;
* use a child domain that lies outside its parent for some outputs.

Output files
----------------------------------------------------------------------------

* the turbulence-recycling averages are stored differently (see *Do I need to do anything?*);
* the restart files now contain all the fields needed for an exact restart;
* some metadata are corrected (units of some TKE budget terms, coordinates in some 1D/2D cases);
* nested physiographic files can now be read with Python (xarray, netCDF4) (6.0.2).

Installation and compilation
----------------------------------------------------------------------------

* Faster and more robust builds (``make -j``, interrupted builds, user modifications with
  ``VER_USER``).
* Works with recent compilers and tools (NVHPC, Intel ifx, CMake 4, Matplotlib 3.11).
* 6.0.2 can be compiled with 64-bit integers (``MNH_INT=8``).

Known problems not yet fixed
----------------------------------------------------------------------------

The list is kept up to date on GitLab:
`issues labelled bug <https://src.koda.cnrs.fr/mesonh/mesonh-code/-/issues?label_name[]=bug&state=opened>`_.
