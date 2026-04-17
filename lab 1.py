import re

def lexical_analyzer(code):
    tokens = []
    # Define patterns
    rules = [
        ('KEYWORD', r'\b(if|else|while|return|int|float|void)\b'),
        ('NUM',     r'\d+(\.\d+)?'),
        ('ID',      r'[a-zA-Z_][a-zA-Z0-9_]*'),
        ('OP',      r'[+\-*/=<>!]'),
        ('PUNCT',   r'[;(),{}]'),
        ('SKIP',    r'[ \n\t]+'),
    ]
    
    # Combine patterns into one regex
    regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in rules)
    
    for match in re.finditer(regex, code):
        kind = match.lastgroup
        value = match.group()
        if kind != 'SKIP':
            tokens.append((kind, value))
    return tokens

sample_code = "int x = 10 + y;"
print(f"Tokens: {lexical_analyzer(sample_code)}")