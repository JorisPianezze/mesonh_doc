.. _hpc_cluster_template:

Template for a new cluster
============================================================================

.. note::

   This page is the template used for every cluster sheet of the :ref:`hpc` section (see :ref:`hpc_belenos` for a filled example).
   To describe a new cluster:

   #. copy :file:`getting_started/run/hpc/cluster_template.rst` to :file:`getting_started/run/hpc/<cluster_name>.rst`;
   #. replace the labels ``hpc_cluster_template`` and ``hpc_cluster_*`` by ``hpc_<cluster_name>`` and ``hpc_<cluster_name>_*``, the title, and every ``TODO``;
   #. remove this note, the rows and the sections that are not relevant;
   #. add the file to the ``toctree`` of :file:`getting_started/run/hpc.rst`.

General rules
----------------------------------------------------------------------------

Machine
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. csv-table:: Main characteristics
   :widths: 35, 65

   "Computing centre", "TODO: centre (city)"
   "Architecture / processor", "TODO: e.g. Atos BullSequana XH2000, 2 × AMD EPYC 7742 (Rome) per node"
   "Cores per node", "TODO"
   "Memory per node", "TODO (partition), i.e. about TODO GB per core when the node is full"
   "GPUs per node", "TODO (or None)"
   "Batch scheduler", "TODO: e.g. SLURM"

File systems
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. csv-table:: File systems of TODO
   :header: "", "Home", "Work", "Store"
   :widths: 25, 25, 25, 25

   "Location", "``$HOME``", "TODO", "TODO"
   "Quota", "TODO / user", "TODO", "TODO"
   "Lifetime / purge", "TODO", "TODO", "TODO"
   "Recommended use", "Meso-NH sources, namelists, scripts", "Run directories", "Archive of inputs/results"

Partitions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. csv-table:: Partitions used by the Meso-NH scripts
   :header: "Partition", "Use", "Time Limit", "Comment"
   :widths: 20, 30, 20, 30

   "``TODO``", "Compute", "TODO", "TODO: memory per node, default partition or not"
   "``TODO``", "Data transfers", "TODO", "TODO (see :ref:`hpc_cluster_transfer`)"
   "``TODO``", "Post-processing", "TODO", "TODO (see :ref:`hpc_cluster_modules`)"
   "``TODO``", "Debugging", "TODO", "TODO: limits (number of jobs, nodes...)"

Specific rules
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* TODO: interactive use (limits in time/memory, batch mode required or not).
* TODO: compatibility between the Meso-NH environment and the pre/post-processing modules.
* TODO: other rules (exclusive nodes by default or not, accounting, network access from compute nodes...).

Resource sizing
----------------------------------------------------------------------------

See first the general rules in :ref:`hpc_general_sizing`. On TODO:

* A full node holds **TODO MPI processes**. Request a multiple of TODO processes when the memory allows it: ``-N 2 -n TODO``...
* When the memory is not sufficient (LIMA, chemistry, aerosols, many nested models, large PREP_REAL_CASE), **under-populate** the nodes.
* TODO: other specificities (launcher options, process placement...).

.. csv-table:: Resources used on TODO
   :header: "Step", "Nodes", "MPI processes", "Time limit", "Example"
   :widths: 20, 12, 15, 13, 40

   "PREP_PGD", "TODO", "TODO", "TODO", "TODO: script (nodes, proc.)"
   "PREP_REAL_CASE", "TODO", "TODO", "TODO", "TODO"
   "SPAWNING", "TODO", "TODO", "TODO", "TODO"
   "MESONH, small domain", "TODO", "TODO", "TODO", "TODO: case NIMAX×NJMAX×NKMAX (nodes, proc.)"
   "MESONH, medium domain", "TODO", "TODO", "TODO", "TODO"
   "MESONH, large domain", "TODO", "TODO", "TODO", "TODO"
   "DIAG", "TODO", "TODO", "TODO", "TODO"
   "Python", "TODO", "TODO", "TODO", "TODO"

.. _hpc_cluster_modules:

Modules
----------------------------------------------------------------------------

Environment set by the Meso-NH profile
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On TODO, :file:`configure` uses by default ``ARCH=TODO``, ``VER_MPI=TODO`` and ``OPTLEVEL=TODO``. The corresponding modules (variable ``MNHENV`` of :file:`configure`) are loaded **automatically** when the profile is sourced; do not load them by hand in the job scripts.

.. warning::

   TODO (optional): warnings about the profile to use (e.g. legacy profile paths in the example scripts, ``MESONH_PROFILE`` to set before submitting them).

Modules for pre/post-processing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

TODO: start with ``module purge`` if the Meso-NH environment must not be loaded at the same time.

.. csv-table:: Modules used by the post-processing scripts
   :header: "Tool", "Module(s)", "Example"
   :widths: 20, 40, 40

   "Python 3", "``TODO``", "TODO"
   "TODO", "``TODO``", "TODO"

Good practices
----------------------------------------------------------------------------

* **Launcher**: TODO (``Mpirun`` wrapper, ``mpirun`` or ``srun``, options). Keep ``-np`` equal to ``#SBATCH -n``.
* **Run directory**: TODO (file system to use, purge policy, archiving of the results).
* **Inputs**: link the PGD databases, GRIB files and files of previous steps with ``ln -sf`` instead of copying them.
* **MPI buffer**: set ``MPI_BUFFER_SIZE`` in :ref:`nam_confz` in all the namelists of 3D cases. Values used on TODO: TODO. TODO: ``NB_PROCIO_R`` / ``NB_PROCIO_W`` for large domains.
* **Memory overflow**: TODO (``--no-requeue``, under-populated nodes, ``--exclusive``...).
* **Workflows**: chain the steps with ``sbatch`` at the end of each script and ``set -e``.
* **Logging**: rename the ``OUTPUT_LISTING*`` files to keep the listings of each step.
* TODO: known problems and workarounds.

Example job scripts
----------------------------------------------------------------------------

MESONH run on full nodes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

From :file:`TODO` (TODO: grid size, nodes, columns per process):

.. code-block:: bash

   #!/bin/sh
   #SBATCH -J TODO
   #SBATCH -N TODO               # nodes number
   #SBATCH -n TODO               # MPI processes = nodes x cores per node
   #SBATCH -o TODO.eo%j
   #SBATCH -e TODO.eo%j
   #SBATCH -t TODO
   #SBATCH -p TODO

   ulimit -c 0
   set -e
   . "${MESONH_PROFILE}"

   export MPIRUN="Mpirun -np TODO"
   time ${MPIRUN} MESONH${XYZ}

Memory-bound pre-processing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

From :file:`TODO` (TODO: step, processes per node):

.. code-block:: bash

   # TODO

Long simulation split into chained segments
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

From :file:`TODO`. Each segment submits the next one:

.. code-block:: bash

   # TODO

Python plots
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

From :file:`TODO`:

.. code-block:: bash

   # TODO

.. _hpc_cluster_transfer:

Data transfer
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

From :file:`TODO` (TODO: storage system and transfer tool):

.. code-block:: bash

   # TODO
