# Shift-Reduce Parser
# Grammar: E->E+E | E*E | (E) | i      (* binds tighter than +)
rules = [('E+E', 'E'), ('E*E', 'E'), ('(E)', 'E'), ('i', 'E')]

s = input("Enter string (use i for id, e.g. i+i*i): ").replace(" ", "") + "$"
stack, i = "", 0
print(f"{'STACK':<12}{'INPUT':<12}ACTION")
while True:
    for rhs, lhs in rules:
        if stack.endswith(rhs):
            if rhs == 'E+E' and s[i] == '*': continue   # '*' first, so shift
            print(f"{stack:<12}{s[i:]:<12}Reduce {lhs} -> {rhs}")
            stack = stack[:-len(rhs)] + lhs
            break
    else:                                                # nothing to reduce
        if s[i] == '$': break
        print(f"{stack:<12}{s[i:]:<12}Shift {s[i]}")
        stack += s[i]; i += 1
print("Accepted" if stack == 'E' else "Rejected")
