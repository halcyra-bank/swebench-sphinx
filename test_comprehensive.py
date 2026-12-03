"""
Comprehensive test for the dict(str, str) rendering fix.
"""
from sphinx.ext.napoleon import Config
from sphinx.ext.napoleon.docstring import GoogleDocstring

test_cases = [
    ("dict(str, str)", "dict(str, str)"),
    ("dict(str,str)", "dict(str,str)"),
    ("list(int)", "list(int)"),
    ("list[int]", "list[int]"),
    ("set(int, str)", "set(int, str)"),
    ("tuple(int, str)", "tuple(int, str)"),
    ("dict(str, str, int)", "dict(str, str, int)"),
    ("Optional[str, int]", "Optional[str, int]"),
    ("dict(str,str,int)", "dict(str,str,int)"),
    ("set(int, str, float)", "set(int, str, float)"),
    ("Union[str, int]", "Union[str, int]"),
    ("Callable[[int, str], bool]", "Callable[[int, str], bool]"),
]

config = Config(
    napoleon_use_param=True,
    napoleon_use_rtype=False,
    napoleon_preprocess_types=True,
    napoleon_type_aliases=None
)

for type_str, expected in test_cases:
    docstring = f"""
One line summary.

Args:
    param ({type_str}): Description
"""

    result = str(GoogleDocstring(docstring, config=config, app=None, what='function', name='test_func', obj=None))
    # Check if the expected type is in the result
    if f":class:`{expected}`" in result:
        print(f"✓ {type_str} -> :class:`{expected}`")
    else:
        print(f"✗ {type_str} -> Expected :class:`{expected}`, got:")
        print(result)
        print()

print("\nAll tests completed!")
