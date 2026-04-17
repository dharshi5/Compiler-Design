class DAGNode:
    def __init__(self, label, left=None, right=None):
        self.label = label
        self.left = left
        self.right = right

def build_dag(expressions):
    node_map = {}  # (label, left, right) -> node_object

    def get_node(label, left=None, right=None):
        key = (label, left, right)
        if key not in node_map:
            node_map[key] = DAGNode(label, left, right)
        return node_map[key]

    for op, left_val, right_val, target in expressions:
        left_node = get_node(left_val)
        right_node = get_node(right_val)
        op_node = get_node(op, left_node, right_node)
        print(f"Target '{target}' points to DAG Node: {op} ({left_val}, {right_val})")

# Example: t1 = a + b; t2 = a + b (t2 should reuse t1's logic)
exprs = [('+', 'a', 'b', 't1'), ('+', 'a', 'b', 't2')]
build_dag(exprs)