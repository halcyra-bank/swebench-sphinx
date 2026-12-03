"""
Test script to reproduce the dict(str, str) rendering issue.
"""
import tempfile
import os
from sphinx.ext.napoleon import GoogleDocstring

# Test case from the issue
docstring = """
One line summary.

Args:
    opc_meta (dict(str, str)): (optional)
"""

config = type('Config', (), {
    'napoleon_use_param': True,
    'napoleon_use_rtype': False,
    'napoleon_preprocess_types': True,
    'napoleon_type_aliases': {}
})()

result = GoogleDocstring(docstring, config)
print("Result:")
print(result)
print("\nExpected: :param opc_meta: (optional) :type opc_meta: dict(str, str)")
