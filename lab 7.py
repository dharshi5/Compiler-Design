def build_ll1_table(grammar, firsts, follows):
    table = {}
    for nt, prods in grammar.items():
        for p in prods:
            # Rule 1: For each terminal 'a' in FIRST(p), add nt -> p to table[nt, a]
            # (Simplified logic for brevity)
            pass 
    return "Table Logic: If FIRST(p) contains ε, use FOLLOW(nt)"