class ActivationRecord:
    def __init__(self, func_name, return_addr, params):
        self.func_name = func_name
        self.return_addr = return_addr
        self.params = params
        self.locals = {}

class ControlStack:
    def __init__(self):
        self.stack = []

    def push(self, record):
        print(f"--- Pushing Frame: {record.func_name} ---")
        self.stack.append(record)

    def pop(self):
        if self.stack:
            res = self.stack.pop()
            print(f"--- Popping Frame: {res.func_name} ---")
            return res

# Simulation
stack = ControlStack()
stack.push(ActivationRecord("main", "0x00", {}))
stack.push(ActivationRecord("factorial", "0x12", {"n": 5}))
stack.pop()