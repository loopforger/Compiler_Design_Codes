# SLR(1) Parser: LR(0) states + FOLLOW sets for reduce moves
from lr_core import *
C, edges = states(None)
action, goto_t = build_table(C, edges, lambda p, la: FOLLOW[GRAMMAR[p][0]])
run("SLR", len(C), action, goto_t)
