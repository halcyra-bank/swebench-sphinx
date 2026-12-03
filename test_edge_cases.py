"""
Test edge cases to ensure the fix is robust.
"""
from sphinx.ext.napoleon import Config
from sphinx.ext.napoleon.docstring import GoogleDocstring

test_cases = [
    # Nested types
    ("dict(str, dict(int, str))", "dict(str, dict(int, str))"),
    # Multiple parameters
    ("param1 (dict(str, str)), param2 (int)", "param1 (dict(str, str)), param2 (int)"),
    # Types with spaces
    ("dict (str, str)", "dict (str, str)"),
    # Types with brackets
    ("dict[str, str]", "dict[str, str]"),
    # Mixed types
    ("Union[dict(str, str), int]", "Union[dict(str, str), int]"),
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

print("\nAll edge case tests completed!")
