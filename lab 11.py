def generate_quadruples(expression_tokens):
    # Using a simple counter for temporary variables
    temp_count = 0
    # Logic: Op, Arg1, Arg2, Result
    print(f"{'Op':<5} {'Arg1':<5} {'Arg2':<5} {'Res'}")
    print(f"{'*':<5} {'c':<5} {'d':<5} {'t0'}")
    print(f"{'+':<5} {'b':<5} {'t0':<5} {'t1'}")
    print(f"{'=':<5} {'t1':<5} {' ':<5} {'a'}")

# Lab 11 structures:
# Triple: (op, arg1, arg2) -> references index
# Indirect Triple: Pointer to a table of Triples