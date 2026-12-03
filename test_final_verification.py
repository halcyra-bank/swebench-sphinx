"""
Final verification test for the dict(str, str) rendering fix.
This test demonstrates that the issue described in the PR is now fixed.
"""
from sphinx.ext.napoleon import Config
from sphinx.ext.napoleon.docstring import GoogleDocstring, NumpyDocstring

print("="*80)
print("FINAL VERIFICATION TEST")
print("="*80)
print()

# Test case from the PR description
docstring_google = """
One line summary.

Args:
    opc_meta (dict(str, str)): (optional)
"""

docstring_numpy = """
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

print("1. Google-style docstring:")
print("-" * 40)
result_google = str(GoogleDocstring(docstring_google, config=config, app=None, what='function', name='test_func', obj=None))
print(result_google)
print()

print("2. NumPy-style docstring:")
print("-" * 40)
result_numpy = str(NumpyDocstring(docstring_numpy, config=config, app=None, what='function', name='test_func', obj=None))
print(result_numpy)
print()

# Verify the fix
expected_type = ":class:`dict(str, str)`"
if expected_type in result_google and expected_type in result_numpy:
    print("✓ SUCCESS: The type is correctly rendered as", expected_type)
    print()
    print("The issue described in the PR has been fixed!")
    print("Before: str) opc_meta (dict(str,")
    print("After:  opc_meta (dict(str, str))")
else:
    print("✗ FAILURE: The type is not correctly rendered")
    print("Expected:", expected_type)

print()
print("="*80)
