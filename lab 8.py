def get_leading(nt, grammar):
    leading = set()
    for prod in grammar[nt]:
        if not prod[0].isupper(): leading.add(prod[0]) # Terminal
        elif len(prod) > 1 and not prod[1].isupper(): leading.add(prod[1]) # Non-term then term
    return leading