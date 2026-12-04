.. _hpc_belenos:

Belenos (Météo-France)
============================================================================

General rules
----------------------------------------------------------------------------

Machine
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. csv-table:: Main characteristics
   :widths: 35, 65

   "Computing centre", "Météo-France (Toulouse)"
   "Architecture / processor", "Atos BullSequana XH2000, 2 × AMD EPYC 7742 (Rome) per node"
   "Cores per node", "128"
   "Memory per node", "256 GB (partition ``normal256``), i.e. about 2 GB per core when the node is full"
   "GPUs per node", "None"
   "Batch scheduler", "SLURM"

File systems
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. csv-table:: File systems of Belenos
   :header: "", "Home", "Work", "Store"
   :widths: 25, 25, 25, 25

   "Location", "``$HOME``", "/scratch/work/username", "hendrix (``ftget`` / ``ftput``, ftp)"
   "Quota", "50 GB / user", "Unlimited", "Unlimited"
   "Lifetime / purge", "Saved", "Every 80 days if not accessed: **a robot cleans the workdir very regularly**", "Saved on disk/tape"
   "Recommended use", "Meso-NH sources, namelists, scripts", "Run directories", "Archive of inputs/results"

Partitions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. csv-table:: Partitions used by the Meso-NH scripts
   :header: "Partition", "Use", "Time Limit", "Comment"
   :widths: 20, 30, 20, 30

   "``normal256``", "Compute", "24 hours", "Nodes with 256 GB. Default compute node."
   "``huge512``", "Compute", "6 hours", "Nodes with 512 GB. Rarely used for PREP_REAL_CASE on very large domain."
   "``transfert``", "Data transfers with hendrix", "6 hours", "1 core, used for ``ftget``/``ftput`` (see :ref:`hpc_belenos_transfer`). Do not transfer data from the compute partitions."
   "``nmipt``", "Post-processing", "3 hours", "Nodes with 512 GB. 1 core, used for Python plots (see :ref:`hpc_belenos_modules`). Do not run Meso-NH on this partition."
   "``debug256``", "Debugging", "1 hour", "Nodes with 256 GB for short tests. 1 job max per user."

Time limits used in the integration cases range from a few minutes (plots) to 24 hours (long LES runs). Longer simulations are split into segments (see :ref:`hpc_general_sizing`).

Specific rules
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

* The interactive shell is limited in time and memory: **compile and run in batch mode** (``sbatch``), including for short tests.
* The Python modules are incompatible with the modules loaded by the Meso-NH profile: plots must be made in a separate job after ``module purge`` (see :ref:`hpc_belenos_modules`).

Resource sizing
----------------------------------------------------------------------------

See first the general rules in :ref:`hpc_general_sizing`. On Belenos:

* A full node holds **128 MPI processes**. Request a multiple of 128 processes when the memory allows it: ``-N 2 -n 256``, ``-N 20 -n 2560``...
* When the memory is not sufficient (LIMA, chemistry, aerosols, many nested models, large PREP_REAL_CASE), **under-populate** the nodes.
* With ``-N`` and ``-n`` both given, SLURM spreads the processes over the nodes.

.. csv-table:: Resources used in the integration cases on Belenos
   :header: "Step", "Nodes", "MPI processes", "Time limit", "Example"
   :widths: 20, 12, 15, 13, 40

   "PREP_PGD", "1", "1 – 20", "0:20 – 2:00", "16JAN/RUN/run_pgd (1 node, 4 proc.)"
   "PREP_REAL_CASE", "1 – 10", "8 – 320", "0:45 – 2:00", "16JAN (1 node, 20 proc.); PANAME/005_coupling1 (4 nodes, 8 proc.: memory-bound)"
   "SPAWNING", "1", "1", "0:20", "16JAN/RUN/run_spa_real"
   "MESONH, small domain", "1 – 4", "16 – 256", "2:00 – 15:00", "16JAN (1 node, 16 proc.); KMAP 150×150×50 (4 nodes, 64 proc.)"
   "MESONH, medium domain", "10 – 20", "320 – 1024", "2:00 – 8:00", "FANNY 250×225×40 (20 nodes, 320 proc.); RECYCLING 200×200×125 (10 nodes, 1024 proc.)"
   "MESONH, large domain", "15 – 32", "1600 – 2560", "2:00 – 24:00", "SUPERCELL 600×600×89 (20 nodes, 2560 proc.); IBM/MUST (15 nodes, 1600 proc.); ICCARE_CORSE (20 nodes, 1920 proc.)"
   "DIAG", "1 – 8", "16 – 120", "0:40 – 4:00", "ICCARE_CORSE/run_diag_2dom.sh (8 nodes, 120 proc., ``--exclusive``)"
   "Python", "1", "1", "0:05 – 0:30", "16JAN/PYTHON/run_python"

.. _hpc_belenos_modules:

Modules
----------------------------------------------------------------------------

Environment set by the Meso-NH profile
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

On Belenos (and Taranis), :file:`configure` uses by default ``ARCH=LXifx`` (Intel oneAPI ``ifx``), ``VER_MPI=MPIINTEL`` (Intel MPI) and ``OPTLEVEL=O2``.

.. warning::

   The default profile written in most integration-case scripts (``profile_mesonh-LXifort-R4I4-MNH-V6-0-0-MPIAUTO-O2``) is a legacy development path. Set ``MESONH_PROFILE`` to your own profile before submitting them:

   .. code-block:: bash
      :substitutions:

      export MESONH_PROFILE=$HOME/MNH-V|MNH_xyz_version_hyphen_current|/conf/profile_mesonh-LXifx-R8I4-MNH-V|MNH_xyz_version_hyphen_current|-MPIINTEL-O2
      sbatch run_mesonh

Modules for pre/post-processing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Always start with ``module purge`` (the Meso-NH environment must not be loaded at the same time):

.. csv-table:: Modules used by the post-processing scripts
   :header: "Tool", "Module(s)", "Example"
   :widths: 20, 40, 40

   "Python 3", "``python/3.10.12``", "All :file:`run_python` scripts"
   "CDO / ecCodes (GRIB regridding)", "``intel/2018.5.274``, ``eccodes/2.20.0``, ``cdo/1.9.8``", ":file:`GRIB/ICONGLOBAL/icosahedral_to_latlon.sh`"

Good practices
----------------------------------------------------------------------------

* **Launcher**: use the ``Mpirun`` wrapper of Meso-NH (``export MPIRUN="Mpirun -np N"``), which calls the ``mpirun`` of the MPI library loaded by the profile. Keep ``-np`` equal to ``#SBATCH -n``.
* **Run directory**: always in ``$WORKDIR``; archive the results on hendrix with ``ftput`` from a job on the ``transfert`` partition as soon as the simulation is finished, since the workdir is purged regularly (every 80 days if files unaccessed).
* **Inputs**: link the PGD databases, GRIB files and files of previous steps with ``ln -sf`` instead of copying them.
* **MPI buffer**: set ``MPI_BUFFER_SIZE`` in :ref:`nam_confz` in all the namelists of 3D cases. Values used on Belenos: 400 (most cases), 600 – 800 (larger domains, LIMA), up to 2000 for the largest grids. For large domains, ``NB_PROCIO_R=8`` / ``NB_PROCIO_W=8`` are used (e.g. SUPERCELL, SNOW_BLOW, FOREFIRE).
* **Memory overflow**: add ``#SBATCH --no-requeue``; under-populate the nodes and add ``#SBATCH --exclusive`` so that the free cores of the nodes are not given to other jobs.
* **Workflows**: chain the steps with ``sbatch`` at the end of each script and ``set -e``; the script :file:`examples/integration_cases/hpc/run_all_BELENOS` submits the first step of all the integration cases.
* **Logging**: rename the ``OUTPUT_LISTING*`` files to keep the listings of each step.


Example job scripts
----------------------------------------------------------------------------

MESONH run on full nodes
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

From :file:`SUPERCELL/02_run_ICE4/run_mesonh` (600 × 600 × 89 points, 20 full nodes, ≈ 140 columns per process):

.. code-block:: bash

   #!/bin/sh
   #SBATCH -J sup_run_supercell
   #SBATCH -N 20                 # nodes number
   #SBATCH -n 2560               # MPI processes = 20 nodes x 128 cores
   #SBATCH -o run.eo%j
   #SBATCH -e run.eo%j
   #SBATCH -t 02:00:00

   ulimit -c 0
   hostname

   . "${MESONH_PROFILE_SUPERCELL:-${MESONH_PROFILE}}"

   export MPIRUN="Mpirun -np 2560"
   ln -sf ../01_prep_ideal/SCELWK500m.* .

   time ${MPIRUN} MESONH${XYZ}

   rm -f file_for_xtransfer pipe_name PRESSURE REMAP*


Memory-bound pre-processing
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

From :file:`PANAME/005_coupling1/run_preal_xyz_1` (PREP_REAL_CASE from AROME files on a 4-domain urban configuration, 2 processes per node):

.. code-block:: bash

   #!/bin/sh
   #SBATCH -J pan_PRE_REAL1
   #SBATCH -N 4                  # nodes number
   #SBATCH -n 8                  # MPI processes (2 per node: memory)
   #SBATCH -o output_PRE_REAL.eo%j
   #SBATCH -e output_PRE_REAL.eo%j
   #SBATCH -t 0:45:00
   #SBATCH --no-requeue          # do not re-queue a job killed by a memory overflow
   #SBATCH -p normal256

   module purge
   ulimit -c 0
   set -e
   . "${MESONH_PROFILE}"
   ...

Long simulation split into chained segments
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

From :file:`ICCARE_CORSE/003_run/run_mesonh_seg1.sh` (2 nested models, 20 nodes, 96 processes per node). Each segment submits the next one:

.. code-block:: bash

   #!/bin/sh
   #SBATCH -J iccare
   #SBATCH --time=12:00:00
   #SBATCH --nodes=20
   #SBATCH --ntasks=1920         # 96 processes per node
   #SBATCH --output=job.out%j

   ulimit -c 0
   . "${MESONH_PROFILE}"

   EXP="SEG01"
   cp -f EXSEG1.nam_${EXP} EXSEG1.nam
   cp -f EXSEG2.nam_${EXP} EXSEG2.nam
   ln -sf ../002_prep/PGD_SIB_*nest* .
   ln -sf ../002_prep/ECMWF_D* .

   time Mpirun -np 1920 MESONH${XYZ}

   mv OUTPUT_LISTING1 OUTPUT_LISTING1_${EXP}_seg1
   sbatch run_mesonh_seg2.sh

Python plots
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

From :file:`16JAN/PYTHON/run_python`:

.. code-block:: bash

   #!/bin/sh
   #SBATCH -J j16_tools
   #SBATCH -N 1
   #SBATCH -n 1
   #SBATCH -o tools.eo%j
   #SBATCH -e tools.eo%j
   #SBATCH -t 00:05:00

   ulimit -c 0
   set -e
   . "${MESONH_PROFILE}"            # only to get $SRC_MESONH
   ln -sf ${SRC_MESONH}/src/LIB/Python/* .

   module purge                     # recommended: Python is incompatible with the Meso-NH modules
   module load python/3.10.12
   python3 plot_16JAN.py

.. _hpc_belenos_transfer:

Data transfer with hendrix
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

From :file:`PANAME/000_get_external_files/script_get_transfert` (the whole workflow is then chained from this job):

.. code-block:: bash

   #!/bin/bash
   #SBATCH -J pan_transfert
   #SBATCH -N 1
   #SBATCH -n 1
   #SBATCH -o transf.eo%j
   #SBATCH -e transf.eo%j
   #SBATCH -t 01:00:00
   #SBATCH -p transfert           # dedicated partition for transfers

   HERE=$(pwd)
   ftget -h hendrix -u $USER /home/$USER/PHYSIO_AND_AROME_PANAME.tar.gz $HERE/PHYSIO_AND_AROME_PANAME.tar.gz
   tar xvfz PHYSIO_AND_AROME_PANAME.tar.gz
   rm -f PHYSIO_AND_AROME_PANAME.tar.gz

   cd ../001_pgd1
   sbatch run_pgd1                # first compute step
