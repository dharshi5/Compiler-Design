def get_first(grammar, symbol, first_sets):
    if symbol in first_sets: return first_sets[symbol]
    if not symbol.isupper(): return {symbol} # Terminal
    
    res = set()
    for prod in grammar.get(symbol, []):
        if prod == 'ε':
            res.add('ε')
        else:
            for char in prod:
                char_first = get_first(grammar, char, first_sets)
                res.update(char_first - {'ε'})
                if 'ε' not in char_first: break
            else: res.add('ε')
    first_sets[symbol] = res
    return res

# Usage example
grammar = {'E': ['TR'], 'R': ['+TR', 'ε'], 'T': ['id']}
firsts = {}
for nt in grammar: get_first(grammar, nt, firsts)
print(f"FIRST Sets: {firsts}")