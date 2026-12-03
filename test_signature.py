from sphinx.util.inspect import stringify_signature, signature

def test_func(x, color=(1, 1, 1), width=5):
    pass

sig = signature(test_func)
print(stringify_signature(sig))