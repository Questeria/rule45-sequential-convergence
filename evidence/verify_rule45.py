"""Independent exact certificate for the periodic-word lemma in the Rule 45 proof.

Run python -B verify_rule45.py. No external modules or source files are required.
The local certificate applies to every period. The direct simulation is a
separate sanity check using the eight table entries and absolute site numbers.
"""
from itertools import product


def check_certificate():
    potentials = {
        "0010": -2, "0011": -3, "0100": -8, "0101": -8, "0110": -6,
        "1001": -2, "1010": -7, "1011": -6, "1100": 0, "1101": 0,
    }
    cases = 0
    for bits in product("01",repeat=5):
        word = "".join(bits)
        if "000" in word or "111" in word:
            continue
        edges = [word[i:i+2] for i in range(4)]
        equal = [int(e[0]==e[1]) for e in edges]
        rise = [int(e=="01") for e in edges]
        fall = [int(e=="10") for e in edges]
        delta = equal[0]-rise[0]
        pairs = equal[0]*equal[2]-rise[0]*rise[2]
        bad = abs(fall[0]-fall[3])
        bound = -6*delta + 4*pairs + potentials[word[:4]]-potentials[word[1:]]
        if bound != bad:
            raise ValueError((word,bad,bound))
        cases += 1
    if cases!=16:
        raise ValueError(cases)
    print("Exact cyclic-word certificate: the identity holds on all 16 five-bit words.")
    # Check the claimed relation between an equal output edge and a rising input.
    # Published table indexed by (left,center,right), 000 first.
    outputs = (1,0,1,1,0,1,0,0)
    for left,centre,right in product((0,1),repeat=3):
        old_rise = centre==0 and right==1
        fresh = outputs[4*left+2*centre+right]
        if (left==fresh)!=old_rise:
            raise ValueError((left,centre,right))
    print("All 8 entries of the local Rule 45 table give the translated-edge identity.")


def sweep(configuration, order, parallel=False):
    bits = list(configuration)
    reference = configuration if parallel else bits
    for i in order:
        triple = (reference[i-1],reference[i],reference[(i+1)%len(bits)])
        bits[i] = int(triple in ((0,0,0),(0,1,0),(0,1,1),(1,0,1)))
    return tuple(bits)


def recurrent_period(state, step):
    path = {}
    while state not in path:
        path[state] = len(path)
        state = step(state)
    return len(path)-path[state]


def audit_small_rings():
    for n in (3,6,9,12):
        order = range(n)
        fixed = {tuple(int((i-shift)%3==0) for i in order) for shift in range(3)}
        basin = {v:v for v in fixed}
        if any(sweep(x,order)!=x for x in fixed):
            raise ValueError("Predicted terminal pattern moved")
        for initial in product((0,1),repeat=n):
            state = initial
            path = set()
            while state not in basin:
                if state in path:
                    raise ValueError(("Unexpected recurrent class",n,state))
                path.add(state)
                state = sweep(state,order)
            for before in path:
                basin[before] = basin[state]
        print(f"Direct in-place table check n={n}: all {len(basin)} states reach the three fixed points.")
    init=(0,)*6
    rev=recurrent_period(init,lambda s:sweep(s,reversed(range(6))))
    synchronous=recurrent_period(init,lambda s:sweep(s,range(6),True))
    if (rev,synchronous)!=(5,2):
        raise ValueError(("Negative control unexpectedly converged",rev,synchronous))
    print(f"Negative controls at n=6 from all zeros: reverse sweep period {rev}, synchronous period {synchronous}.")
    state=init
    states=["".join(map(str,state))]
    while True:
        following=sweep(state,range(6))
        if following==state:
            break
        state=following
        states.append("".join(map(str,state)))
    print("Six-cell example in physical site order:"," -> ".join(states))
    if states!=["000000","101011","001101","001001"]:
        raise ValueError("The manuscript's example differs")


if __name__=="__main__":
    check_certificate()
    audit_small_rings()
