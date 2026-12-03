from typing import Tuple

def foo() -> Tuple[()]:
    """Sample text."""
    return ()

if __name__ == "__main__":
    # Create a minimal Sphinx application
    from sphinx.application import Sphinx
    from sphinx.domains.python import PythonDomain
    from sphinx.util.docutils import docutils_namespace
    import os
    import tempfile

    # Create temporary directories for Sphinx
    srcdir = os.path.join('/workspace/sphinx-doc__sphinx__3.1', 'test_output/source')
    confdir = srcdir
    outdir = os.path.join('/workspace/sphinx-doc__sphinx__3.1', 'test_output/build')
    doctreedir = os.path.join(outdir, '.doctrees')
    os.makedirs(srcdir, exist_ok=True)
    
    # Create conf.py
    with open(os.path.join(confdir, 'conf.py'), 'w') as f:
        f.write('''
extensions = ['sphinx.ext.autodoc']
''')
    
    # Create index.rst
    with open(os.path.join(srcdir, 'index.rst'), 'w') as f:
        f.write('''
Test
====

.. autofunction:: test_empty_tuple.foo
''')

    # Initialize Sphinx
    with docutils_namespace():
        app = Sphinx(srcdir, confdir, outdir, doctreedir, 'html')
        app.build()