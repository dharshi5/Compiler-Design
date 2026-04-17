def simple_code_generator(instructions):
    print(f"// Generated Assembly Code")
    for instr in instructions:
        # Expected format: (operator, arg1, arg2, result)
        op, arg1, arg2, res = instr
        
        if op == '+':
            print(f"LOAD  R0, {arg1}")
            print(f"LOAD  R1, {arg2}")
            print(f"ADD   R0, R1")
            print(f"STORE {res}, R0")
        elif op == '=':
            print(f"LOAD  R0, {arg1}")
            print(f"STORE {res}, R0")
        elif op == '*':
            print(f"LOAD  R0, {arg1}")
            print(f"LOAD  R1, {arg2}")
            print(f"MUL   R0, R1")
            print(f"STORE {res}, R0")

# Example: a = b + c
three_addr_code = [('+', 'b', 'c', 't1'), ('=', 't1', None, 'a')]
simple_code_generator(three_addr_code)