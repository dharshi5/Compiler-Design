class NFAState:
    def __init__(self, id):
        self.id = id
        self.transitions = {} # {char: [states]}
        self.epsilon_transitions = []

def regex_to_nfa_basic(char, state_id):
    """Creates a basic NFA for a single character."""
    s0 = NFAState(state_id)
    s1 = NFAState(state_id + 1)
    s0.transitions[char] = [s1]
    return s0, s1, state_id + 2

# Example: NFA for 'a'
start, end, next_id = regex_to_nfa_basic('a', 0)
print(f"NFA for 'a' created: State {start.id} --a--> State {end.id}")