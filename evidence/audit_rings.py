"""Audit the whole-sweep graph directly for each multiple of three up to 21.

The literal eight-entry rule and fixed physical coordinates are independent of
the shift-register identity. Initial configurations are evaluated in batches.
"""
import numpy as np

RULE = np.array([1,0,1,1,0,1,0,0],dtype=np.uint32)


def audit(n):
    mask = (1<<n)-1
    step = np.empty(mask+1,dtype=np.uint32)
    for start in range(0,mask+1,65536):
        stop = min(start+65536,mask+1)
        board = np.arange(start,stop,dtype=np.uint32)
        for i in range(n):
            left  = (board >> ((i-1)%n)) & 1
            old   = (board >> i) & 1
            right = (board >> ((i+1)%n)) & 1
            index = left*4 + old*2 + right
            board ^= (RULE[index] ^ old) << i
        step[start:stop]=board
    fixed = np.flatnonzero(step==np.arange(mask+1,dtype=np.uint32))
    expected = [sum(1<<i for i in range(start,n,3)) for start in range(3)]
    if sorted(map(int,fixed))!=sorted(expected):
        raise AssertionError(("fixed points",n,fixed))
    jump = np.arange(mask+1,dtype=np.uint32)
    sweeps = 0
    previous_unsettled = len(jump) + 1
    while True:
        following = step[jump]
        unsettled = int(np.count_nonzero(following!=jump))
        if unsettled==0:
            break
        # First-hit distances to the fixed set must occupy every depth from
        # zero to the maximum. A positive plateau leaves a nontrivial cycle.
        if unsettled>=previous_unsettled:
            raise AssertionError(("nontrivial cycle",n))
        previous_unsettled = unsettled
        jump = following
        sweeps += 1
    basins = [int(np.count_nonzero(jump==x)) for x in expected]
    if sum(basins)!=mask+1:
        raise AssertionError(("lost state",n))
    return len(step), basins, sweeps


def main():
    total = 0
    for size in range(3,22,3):
        count, basins, maximum = audit(size)
        print(f"n={size}: {count:,} starts, 3 fixed points, basin sizes {basins}, exact maximum {maximum} sweeps.")
        total += count
    print(f"Total initial rings: {total:,}.")


if __name__=="__main__":
    main()
