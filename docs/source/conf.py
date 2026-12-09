# Adapt this configuration file to new READTHEDOCS

import datetime
import urllib.request
import os
import re

# --------------------------------------------------------
#   Get and modify branching.md
# --------------------------------------------------------

url_branching = "https://src.koda.cnrs.fr/mesonh/mesonh-code/-/raw/MNH-master/BRANCHING.md"

try:
    print(f"[conf.py] Tentative de récupération : {url_branching}")
    urllib.request.urlretrieve(url_branching, "documentation/branching.md")
    print(f"[conf.py] Fichier branching.md récupéré avec succès")
except urllib.error.HTTPError as e:
    print(f"[conf.py] Erreur HTTP {e.code} : {e.reason}")
except urllib.error.URLError as e:
    print(f"[conf.py] Erreur URL : {e.reason}")
except Exception as e:
    print(f"[conf.py] Erreur inattendue : {e}")

if os.path.exists("documentation/branching.md"):
    with open("documentation/branching.md", "r") as f:
        content = f.read()

    content = re.sub(
        r"\*\*\*\s*\n+##\s*Table of contents.*?(?=\n##\s)",
        "",
        content,
        flags=re.DOTALL
    )

    content = re.sub(r"^```mermaid$", "```{mermaid}", content, flags=re.MULTILINE)

    with open("documentation/branching.md", "w") as f:
        f.write(content)
else:

    with open("documentation/branching.md", "w") as f:
        f.write(
            "# Branch Management Strategy\n\n"
            "```{warning}\n"
            "The automatic retrieval of the `BRANCHING.md` file failed during the "
            "build of this documentation.\n\n"
            "You can read it directly on the repository: "
            "<https://src.koda.cnrs.fr/mesonh/mesonh-code/-/raw/MNH-master/BRANCHING.md>\n"
            "```\n"
        )

# --------------------------------------------------------
#   Define the canonical URL if you are using a custom domain on Read the Docs
# --------------------------------------------------------
html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL", "")

# Tell Jinja2 templates the build is running on Read the Docs
if os.environ.get("READTHEDOCS", "") == "True":
    if "html_context" not in globals():
        html_context = {}
    html_context["READTHEDOCS"] = True

# Configuration file for the Sphinx documentation builder.

# -- Project information

project   = 'Meso-NH'
copyright = f'{datetime.date.today().year}, Meso-NH\'s support'
author    = 'Meso-NH\'s support'

# Meso-NH version documented by this branch: the only line to change at a release.
# Also used by rst_prolog below, and read by tools/update_docs.sh of the Meso-NH repository.
mnh_version = (6, 0, 1)
_x, _y, _z = mnh_version
version = f'{_x}.{_y}'        # short X.Y
release = f'{_x}.{_y}.{_z}'   # full X.Y.Z


# -- General configuration

extensions = [
    'sphinx.ext.duration',
    'sphinx.ext.doctest',
    'sphinx.ext.autodoc',
    'sphinx.ext.autosummary',
    'sphinx.ext.intersphinx',
    'sphinxcontrib.bibtex',
    'sphinxcontrib.mermaid',
    'sphinx_substitution_extensions',
    'sphinx_treeview',
    'sphinx_togglebutton',
    'sphinx_design',
    'myst_parser'
]

source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

bibtex_bibfiles        = ['references.bib']
bibtex_default_style   = 'unsrt'
bibtex_reference_style = 'author_year'

intersphinx_mapping = {
    'python': ('https://docs.python.org/3/', None),
    'sphinx': ('https://www.sphinx-doc.org/en/master/', None),
}
intersphinx_disabled_domains = ['std']

templates_path = ['_templates']

# -- Options for HTML output
html_theme = 'sphinx_rtd_theme'
#html_theme = 'cloud'
#html_theme = 'bootstrap'
#html_theme = 'sphinx_book_theme'

html_logo = 'logos/LogoMesoNH-small.png'

html_static_path = ['_static']
html_css_files = ['custom.css']

#html_sidebars = {
#'index': [],
#'**': ['searchbox.html','globaltoc.html','sourcelink.html']
#'**': ['searchbox.html','globaltoc.html','relations.html', 'sourcelink.html']
#}

html_theme_options = {
'repository_url': 'https://github.com/JorisPianezze/mesonh_doc',
'use_repository_button': True,
'navigation_depth': 6,
#'sticky_navigation': True,
#'collapse_navigation': False
#'logo_only': True,
}

# -- Options for EPUB output
epub_show_urls = 'footnote'

rst_prolog = f"""
.. |MNH_branch_current| replace:: MNH-{_x}-{_y}
.. |MNH_pack_current| replace:: PACK-MNH-V{_x}-{_y}-{_z}
.. |MNH_x_version_current| replace:: {_x}
.. |MNH_xy_version_current| replace:: {version}
.. |MNH_xyz_version_current| replace:: {release}
.. |MNH_xyz_version_hyphen_current| replace:: {_x}-{_y}-{_z}
.. |MNH_directory_extract_current| replace:: MNH-V{_x}-{_y}-{_z}
.. |NCOMPRPARAMNOTSET| replace:: -888
.. |NNEGUNDEF| replace:: -999
.. |NUNDEF| replace:: 999
.. |XNEGUNDEF| replace:: -999.0
.. |XUNDEF| replace:: 999.0
"""
