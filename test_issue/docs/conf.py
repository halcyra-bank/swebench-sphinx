import os
import sys
sys.path.insert(0, os.path.abspath('..'))

project = 'sphinx-issue-9575'
copyright = '2021, Jakub Kuczys'
author = 'Jakub Kuczys'

extensions = [
    'sphinx.ext.autodoc',
]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

html_theme = 'alabaster'
html_static_path = ['_static']

autodoc_typehints = "description"
