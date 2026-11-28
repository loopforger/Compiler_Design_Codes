# CLR / LR(1) Parser: LR(1) items, reduce only on the item's own lookahead
from lr_core import *
C, edges = states('$')
action, goto_t = build_table(C, edges, lambda p, la: {la})
run("CLR", len(C), action, goto_t)
