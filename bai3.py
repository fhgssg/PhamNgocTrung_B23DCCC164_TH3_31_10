refs = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3]
FRAMES = 3


def simulate_fifo(refs, frames):
    from collections import deque

    q = deque()  
    inmem = set()  
    faults = 0
    history = []
    for p in refs:
        hit = p in inmem
        if not hit:
            faults += 1
            if len(inmem) < frames:
                inmem.add(p)
                q.append(p)
            else:
                victim = q.popleft()
                inmem.remove(victim)
                inmem.add(p)
                q.append(p)
        history.append((p, hit, sorted(inmem)))
    return faults, history


def simulate_lru(refs, frames):
    inmem = set()
    last_used = {}  
    faults = 0
    history = []
    for t, p in enumerate(refs):
        hit = p in inmem
        if hit:
            last_used[p] = t
        else:
            faults += 1
            if len(inmem) < frames:
                inmem.add(p)
                last_used[p] = t
            else:
                victim = min(inmem, key=lambda x: last_used[x])
                inmem.remove(victim)
                inmem.add(p)
                last_used[p] = t
        history.append((p, hit, sorted(inmem)))
    return faults, history


fifo_faults, fifo_hist = simulate_fifo(refs, FRAMES)
lru_faults, lru_hist = simulate_lru(refs, FRAMES)

print(f"FIFO faults = {fifo_faults}")
for p, hit, mem in fifo_hist:
    print(f"Ref {p:>2} | {'HIT ' if hit else 'MISS'} | Mem: {mem}")

print("\n" + "-" * 40 + "\n")

print(f"LRU  faults = {lru_faults}")
for p, hit, mem in lru_hist:
    print(f"Ref {p:>2} | {'HIT ' if hit else 'MISS'} | Mem: {mem}")
