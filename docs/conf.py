# This file contains function linkcode_resolve, based on
# https://github.com/numpy/numpy/blob/main/doc/source/conf.py,
# which is licensed under the BSD 3-Clause "New" or "Revised"
# license: ./licenses/numpy.rst

import configparser
import os
import sys
import subprocess
import inspect

from importlib.metadata import Distribution
from packaging.requirements import Requirement

sdk_directory = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

sys.path.insert(0, os.path.abspath('.'))
sys.path.insert(0, sdk_directory)

os.system('dwave install --yes inspector')   # To run doctests on examples with inspector

# -- Project information - these are special values used by sphinx. -------

from dwaveoceansdk import __version__ as version

setup_cfg = configparser.ConfigParser()
setup_cfg.read(os.path.join(sdk_directory, 'setup.cfg'))

python_requires = setup_cfg['options']['python_requires']

project = "D-Wave Quantum Computing Products"
author = "D-Wave Quantum Inc."
copyright = 'D-Wave'

rst_prolog = f"""
.. |python_requires| replace:: {python_requires}
"""

# -- General configuration ------------------------------------------------

extensions = [
    'sphinx.ext.autosummary',
    'sphinx.ext.autodoc',
    'sphinx.ext.coverage',
    'sphinx.ext.doctest',
    'sphinx.ext.intersphinx',
    'sphinx.ext.mathjax',
    'sphinx.ext.napoleon',
    'sphinx.ext.todo',
    'sphinx.ext.linkcode',
    'sphinx.ext.githubpages',
    'sphinx.ext.ifconfig',
    'breathe',
    'sphinx_design',
    'reno.sphinxext',
    'sphinx_copybutton',
    'sphinx_sitemap',
]

autosummary_generate = True
numfig = True

# SEO and canonical tags:
html_baseurl = os.environ.get("READTHEDOCS_CANONICAL_URL", "https://docs.dwavequantum.com/en/latest/")
sitemap_url_scheme = "{link}"

source_suffix = {'.rst': 'restructuredtext', '.md': 'restructuredtext'}

# TODO: see if we can do with a smaller config (https://docs.mathjax.org/en/stable/config-files.html)
# (Joel Feb 2022).
templates_path = ['_templates'] # Needed for macros using in reformulating (Quantum Research)
mathjax_path = 'https://cdn.mathjax.org/mathjax/latest/MathJax.js?config=TeX-MML-AM_CHTML'

root_doc = 'index'

language = 'en'

add_module_names = False

exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store', '*/shared/*.rst',
                    'ocean/api_ref_*/README.rst', 'ocean/api_ref_minorminer/source/README.rst',
                    ]

linkcheck_ignore = [r'.clang-format',                    # would need symlink
                    r'setup.cfg',                        # would need symlink (for dimod)
                    r'https://cloud.dwavesys.com/leap',  # redirects, many checks
                    r'https://scipy.org',                # ignores robots
                    r'https://epubs.siam.org',           # ignores robots since Feb 2023
                    r'LICENSE',                          # would need symlink, checked by submodule
                    r'CONTRIBUTING',                     # would need symlink, checked by submodule
                    r'^https?://cloud\.dwavesys\.com/leap(\/.*)?$', # redirects, many checks
                    r'^https?://(.*\.)?cloud\.dwavesys\.com/sapi(\/.*)?$', # not pingable
                    r'^https://www\.sciencedirect\.com\/science\/article\/pii(\/.*)?$', # site rejects robots since March 2023
                    r'^https://onlinelibrary\.wiley\.com(\/.*)?$', # site rejects robots since March 2023
                    r'^http://science\.sciencemag\.org\/content(\/.*)?$', # site rejects robots since March 2023
                    r'^https://iopscience\.iop\.org\/article(\/.*)?$', # site rejects robots since November 2023
                    r'^https://journals\.aps\.org(\/.*)?$', # site rejects robots since October 2024
                    r'^https://doi\.org(\/.*)?PhysRev(.*)?$', # redirects to journals.aps.org above
                    r'^https://ssrn\.com(\/.*)?$', # site rejects robots since October 2024
                    r'^https?://dx\.doi\.org(\/.*)?ssrn\.(.*)?$', # redirects to SSRN above
                    r'^https://support\.dwavesys\.com', # Leap support site rejects robots
                    r'^https://dl.acm.org/doi/10.1145/800157.805047', # site rejects robots since Mar 2025
                    r'^https://ieeexplore\.ieee\.org\/document(\/.*)?$',  # site rejects robots since Mar 2025
                    ]

pygments_style = 'sphinx'

todo_include_todos = False

copybutton_prompt_text = r">>> |\.\.\. |\$ "
copybutton_prompt_is_regexp = True
copybutton_line_continuation_character = "\\"

doctest_global_setup = """

# Set up mocking for DWaveSampler
from dwave.system.testing import MockDWaveSampler
import dwave.system
import hybrid
dwave.system.DWaveSampler = MockDWaveSampler
hybrid.samplers.DWaveSampler = MockDWaveSampler

from dwave.system import *
from dwave.embedding import *

import networkx as nx
import dwave_networkx as dnx
import dwave.graphs

import dimod

from hybrid.samplers import *
from hybrid.core import *
from hybrid.utils import *
from hybrid.decomposers import *
from hybrid.composers import *
from hybrid.flow import *

import penaltymodel

import dwave.inspector

# Setup live testing on leap_sapi_rest
import os
os.environ["SAPI_TOKEN"] = "placeholder until implemented in SDK"
test_api_token_set = False      # TODO: switch back on by setting to True
# hss_spot_check = bool(int(os.environ["HSS_SPOT_CHECK"]))
# Previous line reads from this bash command: export HSS_SPOT_CHECK=$((RANDOM%20==0))
# which is usually 0 but once in 20 tries is 1, which triggers live tests
hss_spot_check = False          # TODO: reenable spot checks with env var

# make sure numpy numeric scalars are printed without their type information,
# e.g. as 3.0 rather than np.float64(3.0).
import numpy
numpy.set_printoptions(legacy='1.25')

# The doctest examples assume ``print_qcdl`` returns the QCDL string, which it
# only does when IPython is not importable; pin that behavior so doctests pass
# regardless of whether IPython is installed in the build environment.
import dwave.gate.utils.display
dwave.gate.utils.display.HAVE_IPYTHON = False
"""

# reduce output noise
doctest_show_successes = False

# -- Breathe configuration ------------------------------------------------

# Path to the cpp xml files
breathe_projects = {
    "minorminer": os.path.join(sdk_directory, 'minorminer/docs/build-cpp/xml/'),
    "dimod": os.path.join(sdk_directory, 'dimod/docs/build-cpp/xml/'),
    "dwave-preprocessing": os.path.join(sdk_directory, 'dwave-preprocessing/docs/build-cpp/xml/'),
    }

breathe_default_members = ('members', )
breathe_default_project = "minorminer"

# We want to build the c++ docs in RTD with all warnings:
if os.environ.get('READTHEDOCS', False):
    subprocess.call('cd ../minorminer/docs/; make cpp', shell=True)
    subprocess.call('cd ../dimod/docs/; make cpp', shell=True)
    subprocess.call('cd ../dwave-preprocessing/docs/; make cpp', shell=True)
    subprocess.call('cd ../dwave-gate/; python dwave/gate/simulator/operation_generation.py', shell=True)

# We want to build the c++ docs in CircleCI without warnings
# and without minorminer because it generates ~500 warnings
if os.environ.get('CI', False):
    os.environ["DOXYGEN_QUIET"] = "YES"
    os.environ["DOXYGEN_WARNINGS"] = "NO"
    os.environ["DOXYGEN_WARN_LOGFILE"] = "/dev/null"
    #subprocess.call('cd ../minorminer/docs/; make cpp > /dev/null 2>&1', shell=True)
    subprocess.call('cd ../dimod/docs/; make cpp > /dev/null 2>&1', shell=True)
    subprocess.call('cd ../dwave-preprocessing/docs/; make cpp > /dev/null 2>&1', shell=True)
    subprocess.call('cd ../dwave-gate/; python dwave/gate/simulator/operation_generation.py', shell=True)

autodoc_type_aliases = {
    "ArrayLike": "numpy.typing.ArrayLike",
    "np.typing.ArrayLike": "numpy.typing.ArrayLike",
    "numpy.typing.ArrayLike": "numpy.typing.ArrayLike",
    "ArraySymbolLike": "ArraySymbol | numpy.typing.ArrayLike",
    "dwave.optimization.typing.ArraySymbolLike": "ArraySymbol | numpy.typing.ArrayLike",
    "_BPPModel": "~dwave.optimization.model.Model",
    "_CVRPModel": "~dwave.optimization.model.Model",
    "_FSSModel": "~dwave.optimization.model.Model",
    "_JSSModel": "~dwave.optimization.model.Model",
    "_KnapsackModel": "~dwave.optimization.model.Model",
    "_QAPModel": "~dwave.optimization.model.Model",
    "_TSPModel": "~dwave.optimization.model.Model",
}

# -- Options for HTML output ----------------------------------------------

html_theme = 'pydata_sphinx_theme'
html_logo = "_static/Ocean.svg"

# Temporary for current pydata_sphinx_theme==0.8. Will update per
# https://pydata-sphinx-theme.readthedocs.io/en/stable/user_guide/branding.html#add-favicons
# when https://github.com/dwavesystems/dwave-ocean-sdk/pull/274 is merged
html_favicon = 'https://www.dwavesys.com/favicon.ico'

html_theme_options = {
    "footer_start": ["copyright"],
    "footer_end": ["ocean-version"],
    "icon_links_label": "Quick Links",
    "icon_links": [
        {
            "name": "GitHub",
            "url": "https://github.com/dwavesystems/dwave-ocean-sdk",
            "icon": "fa-brands fa-square-github",
            "type": "fontawesome",
            "attributes": {
                "aria-label": "github repo link",
            },
        },
        {
            "name": "Leap",
            "url": "https://cloud.dwavesys.com/leap/",
            "icon": "_static/Dots.svg",
            "type": "local",
            "attributes": {
                "class": "nav-link light-theme-icon",
            },
        },
        {
            "name": "Leap",
            "url": "https://cloud.dwavesys.com/leap/",
            "icon": "_static/DotsWhite.svg",
            "type": "local",
            "attributes": {
                "class": "nav-link dark-theme-icon",
            },
        },
    ],
    "collapse_navigation": True,
    "header_links_before_dropdown": 5,
    "navbar_align": "left",
    "show_prev_next": False,
    "logo": {
        "image_light": "_static/DWave.svg",
        "image_dark": "_static/DWaveWhite.svg",
    },
    "secondary_sidebar_items": [
        "page-toc",
        "page-source",
    ],
    "navbar_end": ["navbar-icon-links"],
}
html_sidebars = {
    "**": ["sidebar-nav-bs"],  # remove ads
    "licenses": [],
    "bibliography": [],
    "example_map": [],
}
html_static_path = ['_static']

def substitute_versions(app, docname, source):
    # Unfortunately we cannot use rst_prolog or rst_epilog within a
    # toctree, so we need a more blunt instrument

    # We only want to do the substitutions in packages.rst, so otherwise skip.
    # The substitution should be harmless but this speeds things up a tiny bit
    if "packages" not in docname:
        return

    from dimod import __version__ as dimod_version
    source[0] = source[0].replace("|dimod_version|", dimod_version)

    from dwave.cloud.client import __version__ as cloud_version
    source[0] = source[0].replace("|cloud_version|", cloud_version)

    from dwave.gate import __version__ as gate_version
    source[0] = source[0].replace("|gate_version|", gate_version)

    from dwave.graphs import __version__ as graphs_version
    source[0] = source[0].replace("|graphs_version|", graphs_version)

    from hybrid import __version__ as hybrid_version
    source[0] = source[0].replace("|hybrid_version|", hybrid_version)

    from dwave.inspector import __version__ as inspector_version
    source[0] = source[0].replace("|inspector_version|", inspector_version)

    from dwave_networkx import __version__ as dnx_version
    source[0] = source[0].replace("|dnx_version|", dnx_version)

    from dwave.optimization import __version__ as optimization_version
    source[0] = source[0].replace("|optimization_version|", optimization_version)

    from dwave.preprocessing import __version__ as preprocessing_version
    source[0] = source[0].replace("|preprocessing_version|", preprocessing_version)

    from dwave.samplers import __version__ as samplers_version
    source[0] = source[0].replace("|samplers_version|", samplers_version)

    from dwave.system import __version__ as system_version
    source[0] = source[0].replace("|system_version|", system_version)

    from minorminer import __version__ as minorminer_version
    source[0] = source[0].replace("|minorminer_version|", minorminer_version)


def setup(app):
   app.connect("source-read", substitute_versions)
   app.add_css_file('theme_overrides.css')
   app.add_css_file('cookie_notice.css')
   app.add_js_file('cookie_notice.js')
   app.add_config_value('target', 'sdk', 'env')

# -- Intersphinx ----------------------------------------------------------
intersphinx_mapping = {
    'numpy': ('https://numpy.org/doc/stable/', None),
    'networkx': ('https://networkx.org/documentation/stable/', None),
    'ocean_rns': ('https://docs.dwavequantum.com/projects/leap_sapi/en/latest/', None),
    'python': ('https://docs.python.org/3/', None),
    'requests': ('https://requests.readthedocs.io/en/stable/', None),
    'scipy': ('https://docs.scipy.org/doc/scipy', None),
    'sklearn': ('https://scikit-learn.org/stable/', None),
    'urllib3': ('https://urllib3.readthedocs.io/en/stable/', None),
    }


# -- Linkcode -------------------------------------------------------------
github_map = {'cloud': 'dwave-cloud-client',
              'dimod':  'dimod',
              'gate': 'dwave-gate',
              'graphs': 'dwave-graphs',
              'dwave_networkx': 'dwave_networkx',
              'greedy': 'dwave-greedy',
              'hybrid': 'dwave-hybrid',
              'inspector': 'dwave-inspector',
              'minorminer': 'minorminer',
              'neal': 'dwave-neal',
              'optimization': 'dwave-optimization',
              'penaltymodel': 'penaltymodel',
              'preprocessing': 'dwave-preprocessing',
              'samplers': 'dwave-samplers',
              'system': 'dwave-system',
              'embedding': 'dwave-system',
              'tabu': 'dwave-tabu'}

reqs = map(Requirement, Distribution.from_name('dwave-ocean-sdk').requires)
# note: we exclude extras and packages with environmental markers
pkgs = [Distribution.from_name(req.name) for req in reqs if req.marker is None]
versions = {pkg.name: pkg.version for pkg in pkgs}

def linkcode_resolve(domain, info):
    """
    Find the URL of the GitHub source for dwave-ocean-sdk objects.
    """
    # Based on https://github.com/numpy/numpy/blob/main/doc/source/conf.py
    # Updated to work on multiple submodules and fall back to next-level
    # module for objects such as properties

    if domain != 'py':
        return None

    # Experimental Research section generates dwave-experimental docstrings. Comparing
    # info['module'] to github_map.keys() is more elegant but slower and as yet unneeded.
    if 'dwave.experimental' in info['module']:
        return None

    obj={}
    obj_inx = 0
    obj[obj_inx] = sys.modules.get(info['module'])
    for part in info['fullname'].split('.'):
        obj_inx += 1
        try:
            obj[obj_inx] = getattr(obj[obj_inx - 1], part)
        except Exception:
            pass

    # strip decorators, which would resolve to the source of the decorator
    # https://bugs.python.org/issue34305
    for i in range(len(obj)):
           obj[i] = inspect.unwrap(obj[i])

    fn = None
    for i in range(len(obj)-1, -1, -1):
        try:
           fn = inspect.getsourcefile(obj[i])
           if fn:
              obj_inx = i
              break
        except:
           pass

    linespec = ""
    try:
        source, lineno = inspect.getsourcelines(obj[obj_inx])
        if obj_inx != 0:
           linespec = "#L%d" % (lineno)
    except Exception:
        linespec = ""

    if not fn or not "site-packages" in fn:
       return None

    if ".egg" in fn:
       fn = fn.replace(fn[:fn.index("egg")+len("egg")], "")
    else:
       fn = fn.replace(fn[:fn.index("site-packages")+len("site-packages")], "")

    repo = fn.split("/")[1] if  \
           (fn.split("/")[1] != "dwave") \
           else fn.split("/")[2]

    pm_module = github_map[repo]
    pm_ver = versions[github_map[repo]]
    fn = "https://github.com/dwavesystems/{}/blob/{}{}".format(pm_module, pm_ver, fn)

    return fn + linespec

# global substitutions
rst_epilog = """
.. |copy| unicode:: U+000A9 .. COPYRIGHT SIGN
.. |deg| unicode:: U+00B0
.. |nbsp| unicode:: 0xA0    .. non-breaking space
.. |nb-| unicode:: U+2011  .. Non-breaking hyphen (e.g., "D |nb-| Wave")
    :trim:
.. |reg| unicode:: U+000AE .. REGISTERED SIGN
.. |tm| unicode::  U+2122
.. |Darr| unicode:: U+02193 .. DOWNWARDS ARROW from docutils/parsers/rst/include/isonum.txt
.. |Uarr| unicode:: U+02191 .. UPWARDS ARROW from docutils/parsers/rst/include/isonum.txt

.. |array-like| replace:: array-like
.. _array-like: https://numpy.org/devdocs/glossary.html#term-array_like

.. |adv2| unicode:: Advantage2
.. |adv2_tm| unicode:: Advantage2 U+2122
.. |adv3| unicode:: Advantage3
.. |adv3_tm| unicode:: Advantage3 U+2122
.. |cloud| unicode:: Leap
.. _cloud: https://cloud.dwavesys.com/leap
.. |cloud_tm| unicode:: Leap U+2122
.. _cloud_tm: https://cloud.dwavesys.com/leap
.. |dwave_2kq| unicode:: D U+2011 Wave U+00A0 2000Q
.. |dwave_5kq| unicode:: Advantage
.. |dwave_5kq_tm| unicode:: Advantage U+2122
.. |dwave_short| unicode:: D U+2011 Wave
.. _dwave_short: https://dwavequantum.com
.. |dwave_short_tm| unicode:: D U+2011 Wave U+2122 U+0020
.. |dwave_system| unicode:: D U+2011 Wave U+00A0 System
.. |ocean_tm| unicode:: Ocean U+2122
.. |ocean_sdk| replace:: Ocean software
.. _ocean_sdk: https://github.com/dwavesystems/dwave-ocean-sdk

.. |dwave_launch_tm| unicode:: D U+2011 Wave U+00A0 Launch U+2122
.. _dwave_launch_tm: https://www.dwavesys.com/solutions-and-products/professional-services
.. |dwave_launch| unicode:: D U+2011 Wave U+00A0 Launch
.. _dwave_launch: https://www.dwavesys.com/solutions-and-products/professional-services
.. |dwave_learn_tm| unicode:: D U+2011 Wave U+00A0 Learn U+2122
.. _dwave_learn_tm: https://training.dwavequantum.com
.. |dwave_learn| unicode:: D U+2011 Wave U+00A0 Learn
.. _dwave_learn: https://training.dwavequantum.com
.. |nlstride| unicode:: Stride U+00A0 hybrid U+00A0 solver
.. |nlstride_short| unicode:: Stride U+00A0 solver
.. |nlstride_tm| unicode:: Stride U+2122 U+00A0 hybrid U+00A0 solver

.. |support_email| unicode:: D U+2011 Wave U+00A0 Customer U+00A0 Support
.. _support_email: support@dwavesys.com

.. |doc_operations| replace:: *D-Wave Quantum Computer Operations*
"""

# TODO: check which of these is used

latex_preamble = r"""
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{braket}
\usepackage{siunitx}

\newcommand{\argmin}{\operatornamewithlimits{argmin}}
\newcommand{\argmax}{\operatornamewithlimits{argmax}}
\newcommand{\vc}[1]{{\pmb{#1}}}
\newcommand{\ip}[2]{\langle{#1},{#2}\rangle}
\newcommand{\sign}{\operatorname{sign}}
\newcommand {\pauli}[2]{\hat\sigma_{#1}^{(#2)}}
\newcommand{\tr}{\operatorname{tr}}
"""
