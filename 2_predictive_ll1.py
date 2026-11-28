# Predictive (LL(1)) Parser - table driven, uses a stack
# X = E', Y = T', i = id, empty list [] = epsilon
table = {
    ('E','i'):['T','X'], ('E','('):['T','X'],
    ('X','+'):['+','T','X'], ('X',')'):[], ('X','$'):[],
    ('T','i'):['F','Y'], ('T','('):['F','Y'],
    ('Y','+'):[], ('Y','*'):['*','F','Y'], ('Y',')'):[], ('Y','$'):[],
    ('F','i'):['i'], ('F','('):['(','E',')'],
}
nonterminals = set("EXTYF")

s = input("Enter string (use i for id, e.g. i+i*i): ").replace(" ", "") + "$"
stack, i, ok = ['$', 'E'], 0, True
print(f"{'STACK':<20}{'INPUT':<15}ACTION")
while stack:
    top = stack.pop()
    print(f"{''.join(stack+[top]):<20}{s[i:]:<15}", end="")
    if top in nonterminals:
        rule = table.get((top, s[i]))
        if rule is None: print("ERROR"); ok = False; break
        print(f"{top} -> {''.join(rule) or 'e'}")
        stack += reversed(rule)
    elif top == s[i]:
        print(f"match {top}"); i += 1
    else:
        print("ERROR"); ok = False; break
print("Accepted" if ok else "Rejected")
