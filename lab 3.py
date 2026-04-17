def epsilon_closure(states):
    """Finds all states reachable via epsilon moves."""
    closure = set(states)
    stack = list(states)
    while stack:
        u = stack.pop()
        for v in u.epsilon_transitions:
            if v not in closure:
                closure.add(v)
                stack.append(v)
    return closure

def nfa_to_dfa(nfa_start_state, alphabet):
    dfa_states = {}
    start_closure = tuple(sorted(list(epsilon_closure([nfa_start_state])), key=lambda x: x.id))
    queue = [start_closure]
    dfa_states[start_closure] = {}

    while queue:
        current_set = queue.pop(0)
        for char in alphabet:
            # Move from current set on char
            next_set_raw = []
            for nfa_state in current_set:
                if char in nfa_state.transitions:
                    next_set_raw.extend(nfa_state.transitions[char])
            
            next_set = tuple(sorted(list(epsilon_closure(next_set_raw)), key=lambda x: x.id))
            
            if next_set and next_set not in dfa_states:
                dfa_states[next_set] = {}
                queue.append(next_set)
            
            dfa_states[current_set][char] = next_set
    return dfa_states

print("DFA Construction logic initialized.")