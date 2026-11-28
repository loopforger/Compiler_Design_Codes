# Backtracking Parser
# Grammar: S -> cAd    A -> ab | a
# Tries every rule; if one fails it goes back and tries the next.
G = {'S': [['c', 'A', 'd']], 'A': [['a', 'b'], ['a']]}

def parse(sym, s, i):                 # yields every position where sym can end
    if sym not in G:                  # terminal
        if i < len(s) and s[i] == sym: yield i + 1
        return
    for rule in G[sym]:
        print(f"Try {sym} -> {''.join(rule)} at position {i}")
        yield from seq(rule, s, i)

def seq(rule, s, i):
    if not rule: yield i; return
    for j in parse(rule[0], s, i):
        yield from seq(rule[1:], s, j)

s = input("Enter string (e.g. cad or cabd): ").strip()
print("Accepted" if any(j == len(s) for j in parse('S', s, 0)) else "Rejected")
