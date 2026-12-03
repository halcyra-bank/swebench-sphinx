"""
Test to see how reST renders the type.
"""
from docutils.core import publish_string

# Test 1: Simple dict type
rest1 = ":type opc_meta: :class:`dict(str, str)`"
result1 = publish_string(rest1, writer_name='html')
print("Test 1 - Simple dict type:")
print(result1.decode('utf-8'))
print("\n" + "="*80 + "\n")

# Test 2: What if there's an issue with the parentheses?
rest2 = ":type opc_meta: :class:`dict(str, str`"
result2 = publish_string(rest2, writer_name='html')
print("Test 2 - Unbalanced parentheses:")
print(result2.decode('utf-8'))
print("\n" + "="*80 + "\n")

# Test 3: Check if the issue is with how the type is being generated
rest3 = ":type opc_meta: dict(str, str)"
result3 = publish_string(rest3, writer_name='html')
print("Test 3 - Without :class: wrapper:")
print(result3.decode('utf-8'))
