# Shared code for SLR, CLR and LALR parsers.
# Grammar (edit to try your own, no epsilon rules):  S -> CC,  C -> cC | d
GRAMMAR = [("S'", ["S"]), ("S", ["C", "C"]), ("C", ["c", "C"]), ("C", ["d"])]
NT = {l for l, _ in GRAMMAR}
SYMS = list(dict.fromkeys(x for _, r in GRAMMAR for x in r))

def first_sym(X): return FIRST[X] if X in NT else {X}

def first_follow():
    first = {A: set() for A in NT}
    ch = True
    while ch:
        ch = False
        for A, rhs in GRAMMAR:
            f = first[rhs[0]] if rhs[0] in NT else {rhs[0]}
            if not f <= first[A]: first[A] |= f; ch = True
    follow = {A: set() for A in NT}; follow["S'"] = {'$'}
    ch = True
    while ch:
        ch = False
        for A, rhs in GRAMMAR:
            for k, X in enumerate(rhs):
                if X in NT:
                    f = first_sym2(first, rhs[k+1]) if k + 1 < len(rhs) else follow[A]
                    if not f <= follow[X]: follow[X] |= f; ch = True
    return first, follow

def first_sym2(first, X): return first[X] if X in NT else {X}
FIRST, FOLLOW = first_follow()

# item = (production number, dot position, lookahead)   lookahead None => LR(0) item
def closure(items):
    items = set(items); todo = list(items)
    while todo:
        p, d, la = todo.pop()
        rhs = GRAMMAR[p][1]
        if d < len(rhs) and rhs[d] in NT:
            las = [None] if la is None else (first_sym(rhs[d+1]) if d + 1 < len(rhs) else {la})
            for q, (l, _) in enumerate(GRAMMAR):
                if l == rhs[d]:
                    for b in las:
                        if (q, 0, b) not in items:
                            items.add((q, 0, b)); todo.append((q, 0, b))
    return frozenset(items)

def goto(I, X):
    return closure({(p, d+1, la) for p, d, la in I
                    if d < len(GRAMMAR[p][1]) and GRAMMAR[p][1][d] == X})

def states(start_la):
    C, edges, i = [closure({(0, 0, start_la)})], {}, 0
    while i < len(C):
        for X in SYMS:
            J = goto(C[i], X)
            if J:
                if J not in C: C.append(J)
                edges[(i, X)] = C.index(J)
        i += 1
    return C, edges

def build_table(C, edges, reduce_la):
    action = {}
    def put(k, v):
        if action.get(k, v) != v: print("CONFLICT at", k)
        action[k] = v
    for i, I in enumerate(C):
        for p, d, la in I:
            rhs = GRAMMAR[p][1]
            if d < len(rhs):
                if rhs[d] not in NT: put((i, rhs[d]), ('s', edges[(i, rhs[d])]))
            elif p == 0: put((i, '$'), ('acc',))
            else:
                for a in reduce_la(p, la): put((i, a), ('r', p))
    goto_t = {k: v for k, v in edges.items() if k[1] in NT}
    return action, goto_t

def run(name, nstates, action, goto_t):
    print(f"{name}: {nstates} states")
    for k in sorted(action): print("  ACTION", k, "=", action[k])
    s = input("Enter string (c and d only, e.g. cdd): ").replace(" ", "") + "$"
    stack, i = [0], 0
    while True:
        a = action.get((stack[-1], s[i]))
        print(f"{str(stack):<30}{s[i:]:<8}{a}")
        if a is None: print("Rejected"); return
        if a[0] == 's': stack.append(a[1]); i += 1
        elif a[0] == 'r':
            lhs, rhs = GRAMMAR[a[1]]
            del stack[-len(rhs):]
            stack.append(goto_t[(stack[-1], lhs)])
        else: print("Accepted"); return
