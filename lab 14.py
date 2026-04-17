def data_flow_analysis(blocks, gen, kill):
    # In[B] = Union of Out[P] for all predecessors P
    # Out[B] = Gen[B] U (In[B] - Kill[B])
    
    nodes = list(blocks.keys())
    inf = {node: set() for node in nodes}
    outf = {node: set() for node in nodes}

    # Iterative solver (Fixed-point algorithm)
    for _ in range(10):  # Simplified iterations
        for b in nodes:
            # In[B] = Union of Out of predecessors (simplified here as linear)
            outf[b] = gen[b].union(inf[b] - kill[b])
            
    for b in nodes:
        print(f"Block {b}: IN={inf[b]}, OUT={outf[b]}")

# Example Data
blocks = {'B1': [], 'B2': []}
gen = {'B1': {'d1'}, 'B2': {'d2'}}
kill = {'B1': {'d2'}, 'B2': {'d1'}}
data_flow_analysis(blocks, gen, kill)