# Recursive Descent Parser
# Grammar: E->TE'  E'->+TE'|e  T->FT'  T'->*FT'|e  F->(E)|i   (i = id)
s = input("Enter string (use i for id, e.g. i+i*i): ").replace(" ", "") + "$"
p = 0

def match(c):
    global p
    if s[p] == c: p += 1
    else: raise SyntaxError(f"expected '{c}' at position {p}")

def E(): T(); Ep()
def Ep():
    if s[p] == '+': match('+'); T(); Ep()
def T(): F(); Tp()
def Tp():
    if s[p] == '*': match('*'); F(); Tp()
def F():
    if s[p] == 'i': match('i')
    elif s[p] == '(': match('('); E(); match(')')
    else: raise SyntaxError(f"unexpected '{s[p]}' at position {p}")

try:
    E(); match('$')
    print("Accepted")
except SyntaxError as e:
    print("Rejected:", e)
