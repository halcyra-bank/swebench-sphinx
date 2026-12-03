import re

# Read the file
with open('/testbed/sphinx/ext/napoleon/docstring.py', 'r') as f:
    content = f.read()

# Find and replace the _tokenize_type_spec function
old_function = '''def _tokenize_type_spec(spec: str) -> List[str]:
    def postprocess(item):
        if _default_regex.match(item):
            default = item[:7]
            # can't be separated by anything other than a single space
            # for now
            other = item[8:]

            return [default, " ", other]
        else:
            return [item]

    tokens = list(
        item
        for raw_token in _token_regex.split(spec)
        for item in postprocess(raw_token)
        if item
    )
    return tokens'''

new_function = '''def _tokenize_type_spec(spec: str) -> List[str]:
    def postprocess(item):
        if _default_regex.match(item):
            default = item[:7]
            # can't be separated by anything other than a single space
            # for now
            other = item[8:]

            return [default, " ", other]
        else:
            return [item]

    tokens = list(
        item
        for raw_token in _token_regex.split(spec)
        for item in postprocess(raw_token)
        if item
    )

    # Merge tokens that are part of generic type parameters (e.g., dict(str, str))
    # This prevents commas inside parentheses from being treated as delimiters
    merged_tokens = []
    i = 0
    while i < len(tokens):
        token = tokens[i]
        # Check if this token contains an opening parenthesis
        if '(' in token:
            # Start merging
            merged = token
            i += 1
            # Keep merging until we find the closing parenthesis
            while i < len(tokens) and ')' not in merged:
                merged += tokens[i]
                i += 1
            # Add the merged token
            merged_tokens.append(merged)
        else:
            merged_tokens.append(token)
            i += 1
    return merged_tokens'''

content = content.replace(old_function, new_function)

# Write the file back
with open('/testbed/sphinx/ext/napoleon/docstring.py', 'w') as f:
    f.write(content)

print("Fixed _tokenize_type_spec function")
