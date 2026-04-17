def eliminate_left_recursion(non_terminal, productions):
    """
    productions: list of strings, e.g., ['E+T', 'T'] 
    for E -> E+T | T
    """
    alphas = [p[1:] for p in productions if p.startswith(non_terminal)]
    betas = [p for p in productions if not p.startswith(non_terminal)]
    
    if not alphas:
        return {non_terminal: productions}

    new_nt = non_terminal + "'"
    res = {
        non_terminal: [b + new_nt for b in betas],
        new_nt: [a + new_nt for a in alphas] + ['ε']
    }
    return res

print(f"Eliminated: {eliminate_left_recursion('E', ['E+T', 'T'])}")