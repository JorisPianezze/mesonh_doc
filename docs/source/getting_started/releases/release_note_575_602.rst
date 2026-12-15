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

.. list-table::
   :header-rows: 1
   :widths: 45 55
   :class: wrap-table

   * - If you…
     - What to do
   * - restart a simulation with **turbulence recycling** (``LRECYCL``) from a file written by an older version
     - Not possible anymore: restart from the beginning of the simulation with the new version.
   * - use **molecular viscosity** on temperature, moisture or scalars (``LVISC_TH``, ``LVISC_R``, ``LVISC_SV``)
     - Give a Prandtl number in ``NAM_VISC``. The model now stops if it is missing; it divided by zero before.
   * - give ``CINIFILEPGD`` in your namelist after a **spawning**
     - Nothing, but check it is the right file: it is now really used (it was silently ignored before).
   * - (6.0.2) use **LIMA** with ``LACTIT`` without radiation, or ``LDEPOC`` without ``LSEDC``
     - Nothing: the inconsistent option is corrected automatically and a message is printed in the output listing.


Fixes
----------------------------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 46 10 10
   :class: wrap-table

   * - You use…
     - What was wrong
     - 5.7.5
     - 6.0.2
   * - **Turbulence & LES**
     -
     -
     -
   * - Turbulence recycling (``LRECYCL``)
     - Wrong or crashing in several cases (more than one halo point, parallel runs, restarts)
     - ✔
     - ✔
   * - Leonard terms (``LLEONARD``)
     - Gradients in the y direction computed with the x grid spacing
     - ✔
     - ✔
   * - Mixing length ``CTURBLEN='DELT'`` or ``'DEAR'`` with ``LRMC01``
     - Mesh size not updated at the domain border
     - ✔
     - ✔
   * - Molecular viscosity (``LVISC``) on several processes
     - Results depended on the number of processes
     - ✔
     - ✔
   * - 
     -
     -
     -
   * - **Boundaries and pressure solver**
     -
     -
     -
   * - Open lateral boundaries with more than one halo point (``JPHEXT>1``)
     - Velocity outside the domain never set and growing without bound
     - ✔
     - ✔
   * - Pressure solver ``CPRESOPT='ZRESI'`` with an open boundary
     - Results depended on the number of processes
     - ✔
     - ✔
   * - The default pressure solver on several processes (some domain sizes)
     - Results depended on the number of processes
     - —
     - ✔
   * - 
     -
     -
     -
   * - **Initial perturbations**
     -
     -
     -
   * - White-noise perturbations (``NAM_PERT_PRE``, ``CPERT_KIND='WH'`` or ``'WW'``)
     - Perturbation put on the wrong field at the boundaries, or written outside the domain
     - ✔
     - ✔
   * - 
     -
     -
     -
   * - **Grid nesting**
     -
     -
     -
   * - Several nested models with passive scalars, chemistry, aerosols…
     - Some scalars were not exchanged between the models
     - ✔
     - ✔
   * - Nested models with different microphysics settings
     - Wrong hydrometeors used in the exchange between models
     - ✔
     - ✔
   * - 
     -
     -
     -
   * - **Microphysics**
     -
     -
     -
   * - LIMA with only rain, snow, graupel or hail switched on
     - Some species were not taken into account
     - ✔
     - ✔
   * - LIMA with ``LKHKO``
     - Wrong rain evaporation
     - —
     - ✔
   * - LIMA (6.0)
     - Several small inconsistencies corrected
     - —
     - ✔
   * - Chemistry/aerosols: sedimentation velocity of aerosols (ORILAM)
     - Wrong temperature used
     - —
     - ✔
   * - 
     -
     -
     -
   * - **Surface**
     -
     -
     -
   * - Urban scheme TEB with street trees and/or SPARTACUS
     - Wrong tree parameters used, or crash
     - ✔
     - ✔
   * - Idealised surface fluxes with grid nesting
     - Only the first model was initialised
     - ✔
     - ✔
   * - 
     -
     -
     -
   * - **Wind turbines and fire**
     -
     -
     -
   * - Wind turbines (``LMAIN_EOL``) with mean fields
     - First averaging period wrong; time series one step too short
     - —
     - ✔
   * - Fire model Blaze
     - Edge of the fire front computed from uninitialised values; fuel map read errors ignored
     - ✔
     - ✔
   * - 
     -
     -
     -
   * - **Restarts**
     -
     -
     -
   * - Restart with a TKE turbulence scheme and ``LSPLIT_CFL=.FALSE.``
     - Restart not identical to an uninterrupted run
     - ✔
     - ✔
   * - Restart with snow on vegetation or C2R2
     - Some fields were lost at restart
     - ✔
     - ✔
   * - 
     -
     -
     -
   * - **Diagnostics**
     -
     -
     -
   * - Mean fields (``LMEAN_FIELD``) in a dry run, or with zero wind
     - Crash or wrong mean values
     - ✔
     - ✔
   * - Budgets with ``LTURB_PRECIP``
     - Crash or wrong turbulence terms for the precipitating species
     - ✔
     - ✔
   * - Accumulated droplet deposition (``ACDEP``) with LIMA
     - Never accumulated
     - ✔
     - ✔
   * - Radiation diagnostic ``RADEFF`` (ecRad)
     - Uninitialised values
     - —
     - ✔

✔ fixed in this version · — not concerned (the bug does not exist in this version)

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
