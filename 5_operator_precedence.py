# Operator Precedence Parser
# Grammar: E->E+E | E*E | (E) | i
# '<' = yield (shift)   '=' = equal (shift)   '>' = take (reduce)
T = "i + * ( ) $".split()
rows = {
 'i': {'+':'>', '*':'>', ')':'>', '$':'>'},
 '+': {'i':'<', '+':'>', '*':'<', '(':'<', ')':'>', '$':'>'},
 '*': {'i':'<', '+':'>', '*':'>', '(':'<', ')':'>', '$':'>'},
 '(': {'i':'<', '+':'<', '*':'<', '(':'<', ')':'='},
 ')': {'+':'>', '*':'>', ')':'>', '$':'>'},
 '$': {'i':'<', '+':'<', '*':'<', '(':'<'},
}
valid = {'i', 'E+E', 'E*E', '(E)'}

def top_terminal():
    return next(x for x in reversed(stack) if x != 'E')

s = input("Enter string (use i for id, e.g. i+i*i): ").replace(" ", "") + "$"
stack, i = ['$'], 0
ok = True
while True:
    a, b = top_terminal(), s[i]
    if a == '$' and b == '$': break
    r = rows[a].get(b)
    if r in ('<', '='):
        print(f"{''.join(stack):<10}{s[i:]:<10}Shift {b}")
        stack.append(b); i += 1
    elif r == '>':
        handle = ""
        while True:                                # pop the handle
            if stack[-1] == 'E': handle = 'E' + handle; stack.pop()
            t = stack.pop(); handle = t + handle
            if rows[top_terminal()].get(t) == '<': break
        if stack[-1] == 'E': handle = 'E' + handle; stack.pop()
        if handle not in valid: ok = False; break
        print(f"{''.join(stack):<10}{s[i:]:<10}Reduce {handle} -> E")
        stack.append('E')
    else:
        ok = False; break
print("Accepted" if ok and stack == ['$', 'E'] else "Rejected")
