"""
Test script to reproduce the dict(str, str) rendering issue with proper usage.
"""
from sphinx.ext.napoleon import Config
from sphinx.ext.napoleon.docstring import GoogleDocstring

docstring = """
One line summary.

Args:
    opc_meta (dict(str, str)): (optional)
"""

config = Config(
    napoleon_use_param=True,
    napoleon_use_rtype=False,
    napoleon_preprocess_types=False,
    napoleon_type_aliases=None
)

result = str(GoogleDocstring(docstring, config=config, app=None, what='function', name='test_func', obj=None))
print("Result with napoleon_preprocess_types=False:")
print(result)
print("\n" + "="*80 + "\n")

config2 = Config(
    napoleon_use_param=True,
    napoleon_use_rtype=False,
    napoleon_preprocess_types=True,
    napoleon_type_aliases=None
)

result2 = str(GoogleDocstring(docstring, config=config2, app=None, what='function', name='test_func', obj=None))
print("Result with napoleon_preprocess_types=True:")
print(result2)
