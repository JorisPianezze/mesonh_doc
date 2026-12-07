Marine shallow cumulus convection (BOMEX)
=============================================================

Case description
----------------

The Barbados Oceanographic and Meteorological Experiment (BOMEX) case simulates non-precipitating trade-wind shallow cumulus
convection over the tropical ocean, in steady state, as defined in the LES intercomparison of :cite:t:`siebesma_large_2003`.
Surface fluxes and large-scale forcings (subsidence, radiative cooling and moisture advection) are constant, so that the cloud
layer (between about 500 m and 1500 m) reaches a quasi-stationary state after about 3 h.

Because the cloudy boundary layer is steady and well documented, BOMEX is the classical case to evaluate the shallow convection
mass-flux parameterization (EDKF, :cite:t:`pergaud_parameterization_2009`) together with the 1D turbulence scheme and the
subgrid cloud scheme: entrainment/detrainment, mass-flux profile and cloud fraction can be compared directly to the
intercomparison LES. In Meso-NH it is run in single-column mode.

.. warning::

   This kind of simulation is not parallelized and can only be run on 1 core.

.. note::

   You can find the workflow as well as the namelists and the scripts to launch this case here :

   .. treeview::

      - :dir:`folder` |MNH_directory_extract_current|/examples/integration_cases/local/BOMEX

        - :dir:`folder` 001_prep_ideal : directory to prepare the initial condition
        - :dir:`folder` 002_mesonh : directory to run the model
        - :dir:`folder` 003_python : directory to plot the figure

   The different steps must be performed in the order indicated by the directory numbers.

Numerical set-up
------------------------

.. tab-set::

   .. tab-item:: Grids

      .. list-table::
         :header-rows: 1
         :widths: 40 60

         * - Parameter
           - Value

         * - Domain
           - Cartesian flat domain

         * - Horizontal grid
           - 1 x 1 pt (1D)

         * - Horizontal resolution
           - 40 km

         * - Vertical grid
           - 75 levels (0–3000 m, manual grid)

         * - Vertical spacing
           - Constant 40 m

   .. tab-item:: Dynamics

      .. list-table::
         :header-rows: 1
         :widths: 40 60

         * - Parameter
           - Value

         * - Integration length
           - 28800 s (8 h)

         * - Time step
           - 120 s

         * - Advection (momentum)
           - CEN4TH + RKC4

         * - Lateral boundary condition
           - Cyclic

         * - Coriolis force
           - Enabled (latitude 15°N)

   .. tab-item:: Physics

      .. list-table::
         :header-rows: 1
         :widths: 40 60

         * - Scheme
           - Configuration

         * - Turbulence
           - TKEL (1D, BL89 mixing length)

         * - Cloud microphysics
           - ICE3

         * - Shallow convection
           - EDKF

         * - Deep convection
           - NONE

         * - Radiation
           - NONE

   .. tab-item:: Forcings

      .. list-table::
         :header-rows: 1
         :widths: 50 50

         * - Parameter
           - Value

         * - Sensible heat flux
           - 9.2 W m\ :sup:`-2`

         * - Latent heat flux
           - 6.16e-5 kg m\ :sup:`-2` s\ :sup:`-1`

         * - Friction velocity
           - 0.28 m s\ :sup:`-1`

         * - Roughness length (Z0)
           - 0.035 m

         * - Large-scale forcing
           - Geostrophic forcing + subsidence above 2600 m

   .. tab-item:: Diagnostics

      .. list-table::
         :header-rows: 1
         :widths: 50 50

         * - Parameter
           - Value

         * - LES diagnostics
           - ``LLES_MEAN``, sampled every 300 s, averaged over 18000–21600 s (5 h – 6 h)

Specificities
------------------------
**Scientific specificities**

- Steady trade-wind cumulus over the ocean (no precipitation, no diurnal cycle)
- Prescribed constant surface fluxes and large-scale forcings (geostrophic wind, subsidence, radiative cooling, moisture advection)

**Technical specificities**

- Single column (1 x 1 point), surface fluxes forced through ``NAM_IDEAL_FLUX`` (no surface scheme)
- Large-scale forcing activated with ``LFORCING=T`` and ``NAM_FRC``
- Shallow convection scheme EDKF coupled to the 1D turbulence scheme and to ICE3 (subgrid condensation)

Validation
------------------------
The figure (``plot_BOMEX.py``) shows, averaged over the 6th hour, the profiles of potential temperature, cloud and rain mixing
ratios, subgrid TKE and subgrid fluxes of θ\ :sub:`l` and r\ :sub:`t`. They are to be compared with the LES ensemble of
:cite:t:`siebesma_large_2003` (cloud base around 500 m, cloud top around 1500 m, no rain).

.. figure:: BOMEX.png
   :scale: 50 %
   :alt: Figure for BOMEX

   Figure for BOMEX (see also :download:`BOMEX.pdf`)

Numerical resources
------------------------
1 core, a few minutes (local case).

References
------------------------
- :cite:t:`siebesma_large_2003`
- :cite:t:`pergaud_parameterization_2009`
- :cite:t:`bougeault_parameterization_1989` (BL89 mixing length)
