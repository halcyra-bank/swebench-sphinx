"""
Test to make sure the fix works for NumPy-style docstrings as well.
"""
from sphinx.ext.napoleon import Config
from sphinx.ext.napoleon.docstring import NumpyDocstring

# Test with NumPy-style docstring
docstring = """
One line summary.

Parameters
----------
opc_meta : dict(str, str)
    (optional)
"""

config = Config(
    napoleon_use_param=True,
    napoleon_use_rtype=False,
    napoleon_preprocess_types=True,
    napoleon_type_aliases=None
)

result = str(NumpyDocstring(docstring, config=config, app=None, what='function', name='test_func', obj=None))
print("Result:")
print(result)

# Check if the result contains the expected output
if ":class:`dict(str, str)`" in result:
    print("\n✓ SUCCESS: The type is correctly rendered in NumPy style as :class:`dict(str, str)`")
else:
    print("\n✗ FAILURE: The type is not correctly rendered in NumPy style")
    print("Expected: :class:`dict(str, str)`")
