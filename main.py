import os
import sys

sys.setrecursionlimit(10000)
bc = int.bit_count


def solve_one(u, masks):
    full = (1 << u) - 1
    uniq = []
    seen = set()
    union = 0
    for m in masks:
        if m and m not in seen:
            seen.add(m)
            uniq.append(m)
            union |= m
    if union != full:
        return -1
    if full in seen:
        return 1
    # Drop dominated subsets: a subset of another is never better.
    uniq.sort(key=bc, reverse=True)
    kept = []
    for m in uniq:
        for k in kept:
            if m & ~k == 0:
                break
        else:
            kept.append(m)
    masks = kept

    # Remap elements by increasing frequency, so the least significant
    # uncovered bit is always a rarest uncovered element (fewest options
    # to branch on).
    freq = [0] * u
    for m in masks:
        mm = m
        while mm:
            b = mm & -mm
            freq[b.bit_length() - 1] += 1
            mm ^= b
    order = sorted(range(u), key=freq.__getitem__)
    newpos = [0] * u
    for i, e in enumerate(order):
        newpos[e] = i
    remapped = []
    for m in masks:
        nm = 0
        mm = m
        while mm:
            b = mm & -mm
            nm |= 1 << newpos[b.bit_length() - 1]
            mm ^= b
        remapped.append(nm)
    masks = remapped
    sizes = [bc(m) for m in masks]
    paired = sorted(zip(sizes, masks), reverse=True)
    sizes = [p[0] for p in paired]
    masks = [p[1] for p in paired]
    max_size = sizes[0]
    n = len(masks)

    covering = [[] for _ in range(u)]
    for idx, m in enumerate(masks):
        mm = m
        while mm:
            b = mm & -mm
            covering[b.bit_length() - 1].append(idx)
            mm ^= b

    # Greedy upper bound.
    rem = full
    ub = 0
    while rem:
        best = 0
        best_gain = -1
        for m in masks:
            g = bc(m & rem)
            if g > best_gain:
                best_gain = g
                best = m
        rem &= ~best
        ub += 1

    # Lower bound: the largest subset sizes must add up to the universe.
    total = 0
    lb = ub
    for i, g in enumerate(sizes, 1):
        total += g
        if total >= u:
            lb = i
            break
    if lb >= ub:
        return ub

    # Packed gain tables: for each chunk of 8 elements, a table mapping
    # the chunk's uncovered bits to a big integer whose byte j is how
    # many of those elements subset j covers.  Adding the five chunk
    # values gives every subset's gain on the uncovered set at once.
    vec = [0] * u
    for j, m in enumerate(masks):
        mm = m
        while mm:
            b = mm & -mm
            vec[b.bit_length() - 1] |= 1 << (8 * j)
            mm ^= b
    tables = []
    for chunk in range(5):
        tab = [0] * 256
        for v in range(1, 256):
            lsb = v & -v
            e = chunk * 8 + lsb.bit_length() - 1
            tab[v] = tab[v ^ lsb] + (vec[e] if e < u else 0)
        tables.append(tab)
    t0, t1, t2, t3, t4 = tables

    def gains_of(rem):
        packed = (t0[rem & 255] + t1[(rem >> 8) & 255]
                  + t2[(rem >> 16) & 255] + t3[(rem >> 24) & 255]
                  + t4[rem >> 32])
        return packed.to_bytes(n, "little")

    # Improve the upper bound with greedy runs forced to start from
    # each of the largest subsets.
    for first in masks[:16]:
        rem = full & ~first
        cnt = 1
        while rem:
            if cnt + -(-bc(rem) // max_size) >= ub:
                break
            gains = gains_of(rem)
            rem &= ~masks[gains.index(max(gains))]
            cnt += 1
        else:
            if cnt < ub:
                ub = cnt
                if ub <= lb:
                    return ub

    memo = {}

    def can(rem, k):
        # Can the uncovered set rem be covered with k subsets?
        if not rem:
            return True
        if k == 1:
            return any(rem & ~m == 0 for m in masks)
        seen_k = memo.get(rem)
        if seen_k is not None and seen_k >= k:
            return False
        cnt = bc(rem)
        if cnt > k * max_size:
            memo[rem] = k
            return False
        # Bound: even the k largest gains on rem must reach cnt.
        gains = gains_of(rem)
        bound = 0
        left = k
        for v in range(max(gains), 0, -1):
            if bound + v * left < cnt:
                memo[rem] = k
                return False
            c = gains.count(v)
            if c >= left:
                bound += v * left
                left = 0
                break
            bound += v * c
            left -= c
            if bound >= cnt:
                break
        if left and bound < cnt:
            memo[rem] = k
            return False
        # Branch on a rarest uncovered element: every cover uses one
        # of the subsets covering it.
        e = (rem & -rem).bit_length() - 1
        for idx in sorted(covering[e], key=gains.__getitem__, reverse=True):
            if can(rem & ~masks[idx], k - 1):
                return True
        memo[rem] = k
        return False

    best = ub
    k = ub - 1
    while k >= lb and can(full, k):
        best = k
        k -= 1
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    pos = 1
    answers = []
    for _ in range(nums[0]):
        u = nums[pos]
        m = nums[pos + 1]
        pos += 2
        masks = []
        for _ in range(m):
            k = nums[pos]
            pos += 1
            mask = 0
            for _ in range(k):
                mask |= 1 << nums[pos]
                pos += 1
            masks.append(mask)
        answers.append(str(solve_one(u, masks)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
