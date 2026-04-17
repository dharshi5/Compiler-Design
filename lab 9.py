def closure(items, grammar):
    # If A -> α.Bβ is in closure, add B -> .γ to closure
    new_items = set(items)
    # ... logic to iterate until no more items can be added
    return new_items