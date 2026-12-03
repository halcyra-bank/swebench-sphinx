from sphinx.util.inspect import stringify_signature, signature

def test_empty_tuple(x, color=(), width=5):
    pass

def test_nested_tuple(x, color=((1, 2), (3, 4)), width=5):
    pass

def test_tuple_with_strings(x, color=('red', 'green', 'blue'), width=5):
    pass

def test_single_element_tuple(x, color=(1,), width=5):
    pass

print("Empty tuple:")
sig = signature(test_empty_tuple)
print(stringify_signature(sig))

print("\nNested tuple:")
sig = signature(test_nested_tuple)
print(stringify_signature(sig))

print("\nTuple with strings:")
sig = signature(test_tuple_with_strings)
print(stringify_signature(sig))

print("\nSingle element tuple:")
sig = signature(test_single_element_tuple)
print(stringify_signature(sig))