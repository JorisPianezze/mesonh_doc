.. _hpc:

HPC
============================================================================

This section gathers technical information on how to configure and optimise Meso-NH jobs on the High Performance Computing (HPC) systems on which Meso-NH is regularly run.

* The :ref:`hpc_general` section describes rules that are not specific to a given cluster but apply to most of them (structure of a job script, choice of the number of MPI processes, memory, I/O, job chaining, etc.).

* Each cluster then has its own sheet, built on the same :ref:`template <hpc_cluster_template>`, describing its general rules, how to size the resources, the modules to load and the good practices for this machine.

.. note::

   This section deals with **running** Meso-NH. For the compilation step on each machine, please go to the :ref:`compilation` section (e.g. :ref:`compilation_belenos_meteofrance`).

.. toctree::
   :maxdepth: 2

   hpc/general.rst
   hpc/belenos.rst
   hpc/cluster_template.rst

.. tip::

   To add a new cluster, copy :file:`hpc/cluster_template.rst` to :file:`hpc/<cluster_name>.rst`, fill in every ``TODO``, and add the new file to the ``toctree`` above (before the template).
