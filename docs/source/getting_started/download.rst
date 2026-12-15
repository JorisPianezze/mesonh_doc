.. _download:

Download
=============================================================================

.. note::

    The following instructions assume that you are working on a Linux machine.

Meso-NH package is developed and maintained using |git_link|.
It is strongly recommended, but not mandatory, to download Meso-NH package using :ref:`Git repository <git>`, because:

* It is easier for the `Meso-NH's support <https://mesonh.cnrs.fr/contact/>`_ team to give you some assistance in case of trouble as Git allows us to know exactly what you have changed in the original package ;

* It is easier for you to update to the last version or at least see the changes made for bug fix directly on your installation ;

* Git is strongly recommended if you intend to modify the code.

A :ref:`Tarball (from Zenodo) <tarball>` of Meso-NH package with an associated DOI is also available and can be use to cite Meso-NH in your publications.

.. |git_link| raw:: html

   <a href="https://git-scm.com/" target="_blank">Git</a>

.. _git:

Git repository
-----------------------------------------------------------------------------

Prerequisites
*****************************************************************************

To clone the Meso-NH Git repository the |gitlfs_link| extension, not included by default in the Git package, is required to handle binary (or large) files (LFS meaning Large File Storage). To install this extension:

* either, install the |gitlfs_link| package on your system (you need root access) ;

* or, if not possible, install it in your own environment. For that, you have to :

  * download the git-lfs archive from the link on the |gitlfs_link| web page ;

  * extract the archive and copy the git-lfs binary in a `$HOME/bin` directory by example (create this directory if it doesn't exist) ;

  * execute the following commands :

    .. code-block:: bash

       export PATH=$PATH:$HOME/bin
       git lfs install

    that will set up some filters under the name 'lfs' in the global Git config file `$HOME/.gitconfig`.

.. |gitlfs_link| raw:: html

   <a href="https://git-lfs.github.com/" target="_blank">Git LFS</a>

Cloning
*****************************************************************************

Clone the Meso-NH Git repository from the development branch with the following command:

.. code-block:: bash
   :substitutions:

   git clone https://src.koda.cnrs.fr/mesonh/mesonh-code.git -b |MNH_branch_current| |MNH_directory_extract_current|

that will create the |MNH_directory_extract_current| directory containing a clone (copy) of the Meso-NH's package corresponding to the developpement branch |MNH_branch_current|.

.. warning::

   This version of Meso-NH doesn't correspond to a stable version. By default, you are on the HEAD of the |MNH_branch_current| development branch containing modifications not yet tested. Please continue this documentation to :ref:`check out a given version <check_out_given_version>`. However if you want to stay in this development branch you can go directly to :ref:`compilation` section.

.. _check_out_given_version:

Checking out a given version
*****************************************************************************

Once the repository is cloned, it's better for you to work on a stable version of Meso-NH. To go to the stable |MNH_xyz_version_current| version by example, you have to do:

.. code-block:: bash
   :substitutions:

   cd |MNH_directory_extract_current|
   git checkout -b MYB-MNH-V|MNH_xyz_version_hyphen_current| |MNH_pack_current|

MYB-MNH-V-|MNH_xyz_version_hyphen_current| is the name of the local branch you created and |MNH_pack_current| is the tag on which it is based.

.. note::

   Each PACK-MNH-VX-Y-Z git tag corresponds to a stable MNH-VX-Y-Z version available in :ref:`Tarball (from Zenodo) <tarball>`. The different stable releases are visible :ref:`here <releases>`.

.. tip::

   In the future you could check and update quickly differences with the new version of the package without having to download entirely the full package. Suppose that a new version, for example "PACK-MNH-V9-8-7", is announced. To see the differences with your working copy, do:

   .. code-block:: bash

      git fetch
      git diff HEAD PACK-MNH-V9-8-7

To go to the new version, you can, for example, create a new local branch:

.. code-block:: bash

   git checkout -b MYB-MNH-V9-8-7 PACK-MNH-V9-8-7

At any time, you can also check the latest changes in the Git branch dedicated to the |MNH_xy_version_current|
version before the official release of the "bugN+1" bugfix version.

.. code-block:: bash
   :substitutions:

   git fetch
   git diff HEAD |MNH_branch_current|

And, test this development (not yet official) version by going to this branch:

.. code-block:: bash
   :substitutions:

   git checkout --track origin/|MNH_branch_current|

.. tip::

   The next step is to :ref:`compile <compilation>` Meso-NH package.

.. _tarball:

Tarball (from Zenodo)
-----------------------------------------------------------------------------

You can also download a compressed tarball containing the Meso-NH package from |zenodo_mesonh_link| .
Then untar the file MNH-V |MNH_xyz_version_hyphen_current|.tar.gz where you want :

.. code-block:: bash
   :substitutions:

   tar xvfz MNH-V|MNH_xyz_version_hyphen_current|.tar.gz

.. note::

   Each MNH-VX-Y-Z version available in :ref:`Tarball (from Zenodo) <tarball>` corresponds to a PACK-MNH-VX-Y-Z git tag in the :ref:`Git repository <git>`. The different stable releases are listed :ref:`here <releases>`.

.. tip::

   The next step is to :ref:`compile <compilation>` Meso-NH package.

.. |zenodo_mesonh_link| raw:: html

   <a href="https://doi.org/10.5281/zenodo.15095130" target="_blank">Meso-NH on Zenodo website</a>

.. _what_do_you_download:

What do you download ?
-----------------------------------------------------------------------------

Meso-NH's package contains sources, makefiles, pre-compiled executables, graphic tools and basic and advanced examples.

Hereafter is a quick description of Meso-NH's tree :

.. role:: gray
   :class: text-gray
   
.. treeview::

   - :dir:`folder` |MNH_directory_extract_current|/

     - :dir:`folder` bin/ :gray:`: Miscellaneous scripts for compilation and execution`
     - :dir:`folder` conf/ :gray:`: Location of profile_mesonh files (`:ref:`compilation`:gray:`)`
     - :dir:`folder` docs/ :gray:`: Documentation files`

       - :dir:`folder` legacy/

         - :dir:`file` A-INSTALL :gray:`: Historical instructions to install Meso-NH`

       - :dir:`file` compile.txt :gray:`: Text version of the` :ref:`compilation` :gray:`page`
       - :dir:`file` download.txt :gray:`: Text version of this page`
       - :dir:`file` python_environment.txt :gray:`: Instructions to install the Python environment for the plotting scripts of the examples`
       - :dir:`file` README.md

     - :dir:`folder` examples/ :gray:`: Tests cases and benchmarks (`:ref:`compilation`:gray:`)`

       - :dir:`folder` bench/
       - :dir:`folder` integration_cases/
       - :dir:`folder` test_cases/
       - :dir:`folder` tutorials/
     
     - :dir:`folder` exe/ :gray:`: Links to binary` :ref:`compiled <compilation>` :gray:`programs`
     - :dir:`folder` pub/ :gray:`: Public tools`
     - :dir:`folder` src/
     
       - :dir:`folder` ACLIB/ :gray:`: ACLIB's source code`
       - :dir:`folder` ARCH_SRC/ :gray:`: Architecture-specific source code`
       - :dir:`folder` LIB/ :gray:`: External libraries (ECCODES, ECRAD, NETCDF, OASIS, ...)`
       
         - :dir:`folder` BITREP/
         - :dir:`folder` COMPRESS4LFI/
         - :dir:`folder` FOREFIRE/
         - :dir:`folder` ISORROPIA/
         - :dir:`folder` MEGAN/
         - :dir:`folder` MPIvide/
         - :dir:`folder` NEWLFI/
         - :dir:`folder` Python/
         - :dir:`folder` RAD/
         - :dir:`folder` RTTOV-14.1-patches/
         - :dir:`folder` s4py/
         - :dir:`folder` tensorproductmultigrid_Source/
         - :dir:`file` eccodes-2.41.0-Source.tar.gz
         - :dir:`file` hdf5-2.2.0.tar.gz
         - :dir:`file` libaec-1.1.7.tar.gz
         - :dir:`file` netcdf-c-4.10.1.tar.gz
         - :dir:`file` netcdf-fortran-4.6.4.tar.gz
         - :dir:`file` oasis3-mct_5.2.tar.gz
         - :dir:`file` toy_2.0.tar.gz
         - :dir:`file` zstd-1.5.7.tar.gz
         
       - :dir:`folder` MNH/ :gray:`: Meso-NH's source code`
       - :dir:`folder` PHYEX/ :gray:`: PHYEX's source code`
       - :dir:`folder` SURFEX/ :gray:`: SURFEX's source code`
       - :dir:`file` configure :gray:`: Script to configure Meso-NH (`:ref:`compilation`)
       - :dir:`file` job_make_mesonh_* :gray:`: Script to` :ref:`compile <compilation>` :gray:`Meso-NH`
       - :dir:`file` job_make_examples_* :gray:`: Script to launch examples on different computers`
       - :dir:`file` Makefile :gray:`: Script for` :ref:`compilation`
       - :dir:`file` Makefile.MESONH.mk :gray:`: Script for` :ref:`compilation`
       - :dir:`file` Rules.* :gray:`: Compiled options for various compilers`

     - :dir:`folder` tests/

       - :dir:`folder` lint/ :gray:`: Static checks of the Fortran sources`
       - :dir:`folder` unit/ :gray:`: Unit tests`

     - :dir:`folder` tools/

       - :dir:`folder` git-hooks/ :gray:`: Git hook checking the minimum rules on Fortran sources`

     - :dir:`file` BRANCHING.md :gray:`: Branch naming and workflows`
     - :dir:`file` CI.md :gray:`: Continuous integration pipeline`
     - :dir:`file` CONTRIBUTING.md :gray:`: How to report a bug and contribute`
     - :dir:`file` README.md
     - :dir:`file` Licence_CeCILL-C_V1-en.txt
     - :dir:`file` Licence_CeCILL-C_V1-fr.txt
     - :dir:`file` LICENSE
     
.. note::

   * `MNHPy <https://github.com/QuentinRodier/MNHPy>`_ is a python library used to plot Meso-NH outputs.
   * ACLIB is the externalized chemistry and aerosols of Meso-NH and other models.   
   * PHYEX is the externalized atmospheric physics common to AROME and HARMONIE-AROME.
   * SURFEX is the externalized surface physics (also used in AROME and ARPEGE).

.. _releases:

Releases
------------------------------------------------------------------------

.. csv-table:: Releases of Meso-NH
   :header: "Date", "Tarball", "Git tag", "Release note"
   :widths: 30, 40, 40, 40
   
   "15/12/2026", "`6-0-2 <https://src.koda.cnrs.fr/mesonh/mesonh-code/-/archive/PACK-MNH-V6-0-2/mesonh-code-PACK-MNH-V6-0-2.tar.gz>`_", "`PACK-MNH-V6-0-2 <https://src.koda.cnrs.fr/mesonh/mesonh-code/-/tree/PACK-MNH-V6-0-2?ref_type=tags>`_", ":ref:`6-0-2 <release_note_575_602>`"
   "10/07/2026", "`6-0-1 <https://src.koda.cnrs.fr/mesonh/mesonh-code/-/archive/PACK-MNH-V6-0-1/mesonh-code-PACK-MNH-V6-0-1.tar.gz>`_", "`PACK-MNH-V6-0-1 <https://src.koda.cnrs.fr/mesonh/mesonh-code/-/tree/PACK-MNH-V6-0-1?ref_type=tags>`_", ":ref:`6-0-1 <release_note_601>`"
   "19/03/2026", "`6-0-0 <https://src.koda.cnrs.fr/mesonh/mesonh-code/-/archive/PACK-MNH-V6-0-0/mesonh-code-PACK-MNH-V6-0-0.tar.gz>`_", "`PACK-MNH-V6-0-0 <https://src.koda.cnrs.fr/mesonh/mesonh-code/-/tree/PACK-MNH-V6-0-0?ref_type=tags>`_", ":ref:`6-0-0 <release_note_600>`"
   "","","",""
   "15/12/2026", "`5-7-5 <https://zenodo.org/records/21991717/files/mesonh-code-PACK-MNH-V5-7-5.tar.gz?download=1>`_", "`PACK-MNH-V5-7-5 <https://src.koda.cnrs.fr/mesonh/mesonh-code/-/tree/PACK-MNH-V5-7-5?ref_type=tags>`_", ":ref:`5-7-5 <release_note_575_602>`"
   "11/08/2026", "`5-7-4 <https://zenodo.org/records/21991717/files/mesonh-code-PACK-MNH-V5-7-4.tar.gz?download=1>`_", "`PACK-MNH-V5-7-4 <https://src.koda.cnrs.fr/mesonh/mesonh-code/-/tree/PACK-MNH-V5-7_4?ref_type=tags>`_", ":ref:`5_7_4 <release_note_574>`"
   "04/05/2026", "`5-7-3 <https://zenodo.org/records/20443603/files/mesonh-code-PACK-MNH-V5-7-3.tar.gz?download=1>`_", "`PACK-MNH-V5-7-3 <https://src.koda.cnrs.fr/mesonh/mesonh-code/-/tree/PACK-MNH-V5-7-3?ref_type=tags>`_", ":ref:`5-7-3 <release_note_573>`"
   "16/05/2025", "`5-7-2 <https://zenodo.org/records/15698760/files/MNH-V5-7-2.tar.gz?download=1>`_", "`PACK-MNH-V5-7-2 <https://src.koda.cnrs.fr/mesonh/mesonh-code/-/tree/PACK-MNH-V5-7-2?ref_type=tags>`_", ":ref:`5-7-2 <release_note_572>`"
   "04/09/2024", "`5-7-1 <https://zenodo.org/records/15095131/files/MNH-V5-7-1.tar.gz?download=1>`_", "`PACK-MNH-V5-7-1 <https://src.koda.cnrs.fr/mesonh/mesonh-code/-/tree/PACK-MNH-V5-7-1?ref_type=tags>`_", "`5-7-1 <http://mesonh.aero.obs-mip.fr/mesonh57/Download?action=AttachFile&do=view&target=WHY_BUGFIX_571.pdf>`_"
   "11/01/2024", "`5-7-0 <http://mesonh.aero.obs-mip.fr/mesonh/dir_open/dir_MESONH/MNH-V5-7-0.tar.gz>`_", "`PACK-MNH-V5-7-0 <https://src.koda.cnrs.fr/mesonh/mesonh-code/-/tree/PACK-MNH-V5-7-0?ref_type=tags>`_", "`5-7-0 <http://mesonh.aero.obs-mip.fr/mesonh57/Download?action=AttachFile&do=view&target=update_from_masdev56_to_570.pdf>`_"

Starting with version 6.0, minor versions will be maintained for two years from the release date of the next minor version. 
For example, version 5.7 will be maintained until March 19, 2028, two years after the release date of 6.0. Maintenance means that we will continue to release a version that only includes additional bugfix (the letter Z in the 5.7.Z version numbering).

A minimum of one new minor version (X.Y) and two bug fixes (X.Y.Z) will be released per year. 
