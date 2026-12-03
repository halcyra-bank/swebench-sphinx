"""
Test script to reproduce the dict(str, str) rendering issue.
"""
import re

# The regex that's currently used
_google_typed_arg_regex = re.compile(r'(.+?)\(\s*(.*[^\s]+)\s*\)')

# Test the regex
test_input = "opc_meta (dict(str, str))"
match = _google_typed_arg_regex.match(test_input)
if match:
    name = match.group(1).strip()
    type_str = match.group(2)
    print(f"Name: '{name}'")
    print(f"Type: '{type_str}'")
else:
    print("No match")

# Test _convert_type_spec logic
def _convert_type_spec(_type):
    """Current implementation"""
    if _type == 'None':
        return ':obj:`None`'
    else:
        return ':class:`%s`' % _type

result = _convert_type_spec(type_str)
print(f"Converted type: {result}")
print(f"\nExpected: :class:`dict(str, str)`")
print(f"Actual: {result}")
