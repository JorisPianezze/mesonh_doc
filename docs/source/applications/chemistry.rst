Chemistry
============================================================================

.. warning::

   This section is not finished yet.

General Description
----------------------------------------------------------------------------
 
Meso-NH includes an on-line atmospheric chemistry module :cite:p:`tulet_2003`. *On-line* means that chemical species are prognostic scalar variables of the model. They are
advected, mixed by turbulence and transported by convection with the same numerical schemes, grid and time step as the meteorological variables. They
interact with the resolved and parameterized physics at every time step. No separate chemistry-transport model is run off-line on stored meteorological fields.
 
The chemistry module can be used at every scale Meso-NH covers, from the regional scale (air quality, transboundary pollution, long-range
transport) to the cloud scale and to large-eddy simulations (chemistry in convective clouds, chemical processes in the boundary layer). It is
compatible with grid nesting and with the parallelisation of the model.

.. warning::
 
   Chemistry significantly increases the cost of a simulation. Around 100 additional scalar variables have to be transported, and the
   chemical system has to be solved at every grid point and every time step. The chemical solver usually dominates the computing time.
   Optimised compilation options are strongly recommended for production runs. **METTRE UN CHIFFRE**

The chemistry module includes the following processes:
 
* **Gas-phase chemistry**: the chemical reactions between gaseous species of a reduced chemical mechanism (e.g. ReLACS, Crassier et al., 2000), including photolysis. Implementation in :ref:`aclib` externalized library.
* **Cloud chemistry**: the gas/liquid mass transfer of soluble species into cloud droplets and raindrops, aqueous-phase reactions, pH, and the
  redistribution of dissolved species by the microphysical processes (autoconversion, accretion, sedimentation). As an option, it also
  includes the retention of dissolved species in precipitating ice during riming and freezing (Leriche et al., 2013).
* **Photolysis**: photolysis rates are interpolated from a look-up table pre-computed with the TUV radiative transfer model. They can also be
  computed on-line, and they can be modified by the presence of clouds.
* **Surface exchanges**: emissions and dry deposition of chemical species are handled by the SURFEX surface model.
* **Convective transport and scavenging**: chemical species are transported by the deep convection scheme. An optional scavenging by
  convective precipitation and a production of NOx by lightning are also available.
* **Aerosols**: the module can be coupled with the ORILAM aerosol scheme (Tulet et al., 2005) and with the dust and sea-salt schemes. These
  schemes are described in a separate section.

Chose the chemical reactions scheme
----------------------------------------------------------------------------

Before running a Meso-NH simulation you need to define the chemistry reaction scheme you want to use. Meso-NH accepts the following scheme.
You can generate your own chemistry scheme with ... program. This scheme is stored in BASIC.f90 file and you need to compile Meso-NH with this file to have the new chemistry reactional scheme.

Run a simulation with chemistry
----------------------------------------------------------------------------

Two examples are given below:
 
* an idealised case, where the chemical fields are initialised from vertical profiles;
* a real case, where the chemical fields are initialised and forced at the lateral boundaries from a large-scale chemistry model.

.. warning::

   Ajouter le cas 0D ?

.. toctree::
   :maxdepth: 1
 
   chemistry_ideal_case
   chemistry_real_case
