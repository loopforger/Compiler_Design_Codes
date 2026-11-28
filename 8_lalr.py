# LALR(1) Parser: build LR(1) states, then merge states having the same core
from lr_core import *
C, E = states('$')
cores, new, m = {}, [], {}
for i, I in enumerate(C):
    core = frozenset((p, d) for p, d, _ in I)
    if core not in cores: cores[core] = len(new); new.append(set())
    new[cores[core]] |= I; m[i] = cores[core]
edges = {(m[i], X): m[j] for (i, X), j in E.items()}
action, goto_t = build_table(new, edges, lambda p, la: {la})
run("LALR", len(new), action, goto_t)
