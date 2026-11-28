"""Exact inverse-image audit of sequential Rule 45 by ChatGPT 6.2 Astra.

Run next to manuscript.typ with python -B astra_verify.py. Requires Python
3.10 or later and only its standard library. Sites are physically labeled,
with site zero updated first and the right neighbor at site i+1 modulo n.
"""

from fractions import Fraction
from functools import cache
from itertools import combinations, product
from pathlib import Path
import re


class Diagram:
    """A reduced ordered binary decision diagram for sets of n-bit rings."""

    def __init__(self, n):
        self.n = n
        # Terminals 0 and 1 have sentinel level n, after the last variable.
        self.nodes = [(n, 0, 0), (n, 1, 1)]
        self.unique = {}
        self.ite_cache = {}
        self.variable = [self.intern(i, 0, 1) for i in range(n)]
        self.rules = []
        for i in range(n):
            # Expand Wolfram number 45 over the right, center and left bits.
            values = [(45 >> j) & 1 for j in range(8)]
            for site in ((i + 1) % n, i, (i - 1) % n):
                values = [self.ite(self.variable[site], values[j + 1], values[j])
                          for j in range(0, len(values), 2)]
            self.rules.append(values[0])

    def intern(self, site, low, high):
        if low == high:
            return low
        key = site, low, high
        if key not in self.unique:
            self.unique[key] = len(self.nodes)
            self.nodes.append(key)
        return self.unique[key]

    def ite(self, condition, yes, no):
        """Canonical diagram for 'if condition then yes else no'."""
        if condition < 2:
            return yes if condition else no
        if yes == no:
            return yes
        if (yes, no) == (1, 0):
            return condition
        key = condition, yes, no
        if key not in self.ite_cache:
            top = min(self.nodes[root][0] for root in key)
            branches = [self.nodes[root][1:] if self.nodes[root][0] == top else (root, root)
                        for root in key]
            low, high = zip(*branches)
            self.ite_cache[key] = self.intern(top, self.ite(*low), self.ite(*high))
        return self.ite_cache[key]

    def singleton(self, bits):
        root = 1
        for i in reversed(range(self.n)):
            low, high = (0, root) if bits[i] else (root, 0)
            root = self.intern(i, low, high)
        return root

    def predecessor(self, roots, site):
        """Substitute the local update for this site's variable in each target."""
        @cache
        def substitute(node):
            level, low, high = self.nodes[node]
            if level > site:
                return node
            if level == site:
                return self.ite(self.rules[site], high, low)
            return self.ite(self.variable[level], substitute(high), substitute(low))

        return [substitute(root) for root in roots]

    def count(self, root):
        @cache
        def below(node):
            if node < 2:
                return node
            level, low, high = self.nodes[node]
            # A skipped variable can independently take either bit value.
            return sum(below(child) << (self.nodes[child][0] - level - 1)
                       for child in (low, high))

        return below(root) << self.nodes[root][0]


def basin_row(n):
    diagram = Diagram(n)
    roots = [diagram.singleton([i % 3 == phase for i in range(n)]) for phase in range(3)]
    sizes = [1, 1, 1]
    max_sweeps = 0
    while sum(sizes) < (1 << n):
        prior_roots = roots
        prior_total = sum(sizes)
        # Preimages compose in reverse order, even though sites update forward.
        for site in reversed(range(n)):
            roots = diagram.predecessor(roots, site)
        if any(diagram.ite(old, new, 1) != 1 for old, new in zip(prior_roots, roots)):
            raise ValueError(("Prior basin does not lie inside next preimage", n))
        if any(diagram.ite(a, b, 0) for a, b in combinations(roots, 2)):
            raise ValueError(("Basins overlap", n))
        sizes = [diagram.count(root) for root in roots]
        if sum(sizes) <= prior_total:
            raise ValueError(("Uncovered recurrent set", n, sizes))
        max_sweeps += 1
    if sum(sizes) != 1 << n:
        raise ValueError(("Cardinality", n, sizes))
    return [n, 1 << n, *sizes, max_sweeps]


def cyclic_certificate(source):
    graph = {}
    nonzero_words = set()
    for letters in product("01", repeat=5):
        word = "".join(letters)
        if "000" in word or "111" in word:
            continue
        pairs = [word[i:i + 2] for i in range(4)]
        equal = [int(pair in ("00", "11")) for pair in pairs]
        rise = [int(pair == "01") for pair in pairs]
        fall = [int(pair == "10") for pair in pairs]
        difference = abs(fall[0] - fall[3])
        if difference:
            nonzero_words.add(word)
        weights = equal[0] - rise[0], equal[0] * equal[2] - rise[0] * rise[2], difference
        graph.setdefault(word[:4], []).append((word[1:], weights))

    cycles = []

    def visit(start, node, path, sums):
        for dest, weights in graph[node]:
            total = tuple(a + b for a, b in zip(sums, weights))
            if dest == start:
                cycles.append(total)
            elif dest > start and dest not in path:
                # Rooting each cycle at its least vertex counts it once.
                visit(start, dest, path | {dest}, total)

    for node in graph:
        visit(node, node, {node}, (0, 0, 0))
    for (a, b, c), (d, e, f) in combinations(cycles, 2):
        determinant = a * e - b * d
        if determinant:
            alpha = Fraction(c * e - f * b, determinant)
            beta = Fraction(a * f - d * c, determinant)
            break
    else:
        raise ValueError("Cycle equations are underdetermined")
    if any(alpha * a + beta * b != c for a, b, c in cycles):
        raise ValueError("Cycle equations are inconsistent")

    # Recover the vertex potential from one normalization and check every edge.
    potential = {"1100": 0}
    queue = ["1100"]
    for node in queue:
        for dest, (a, b, c) in graph[node]:
            value = potential[node] + alpha * a + beta * b - c
            if dest in potential and value != potential[dest]:
                raise ValueError(("Inconsistent potential", node, dest))
            if dest not in potential:
                potential[dest] = value
                queue.append(dest)

    lines = source.splitlines()
    table = next(line for line in lines if "[$H$]" in line)
    words = re.findall(r'#w\("([01]{4})"\)', table)
    values = [int(value) for value in re.findall(r'\[\$(-?\d+)\$\]', table)]
    printed = dict(zip(words, values, strict=True))
    nonzero_line = next(line for line in lines if "value of each side is one" in line)
    printed_nonzero = re.findall(r'#w\("([01]{5})"\)', nonzero_line)
    if len(graph) != 10 or sum(map(len, graph.values())) != 16 or set(potential) != set(graph):
        raise ValueError("Incomplete overlap graph")
    if potential != printed or (alpha, beta) != (-6, 4):
        raise ValueError(("Mismatch to manuscript certificate", potential, alpha, beta))
    if sorted(nonzero_words) != sorted(printed_nonzero):
        raise ValueError(("Mismatch to listed nonzero words", nonzero_words))
    print(f"Overlap graph: {len(graph)} vertices, 16 edges, {len(cycles)} simple cycles. "
          f"Recovered coefficients {alpha}, {beta}, all ten potentials and all six nonzero words.")


def direct_controls():
    def step(board, mode):
        result = list(board)
        order = reversed(range(len(board))) if mode == "reverse" else range(len(board))
        for i in order:
            read = board if mode == "parallel" else result
            index = 4 * read[i - 1] + 2 * read[i] + read[(i + 1) % len(board)]
            result[i] = (45 >> index) & 1
        return tuple(result)

    for mode, expected in (("forward", 1), ("reverse", 5), ("parallel", 2)):
        state = (0,) * 6
        seen = {}
        while state not in seen:
            seen[state] = len(seen)
            state = step(state, mode)
        period = len(seen) - seen[state]
        if period != expected:
            raise ValueError((mode, period))
        if mode == "forward":
            trace = ["".join(map(str, state)) for state in seen]
            if trace != ["000000", "101011", "001101", "001001"]:
                raise ValueError(("Six-cell trace", trace))
        print(f"Six cells, all-zero start: {mode} period {period}.")
    for left, center, right in product((0, 1), repeat=3):
        output = (45 >> (4 * left + 2 * center + right)) & 1
        if (output == left) != ((center, right) == (0, 1)):
            raise ValueError(("Translated-edge equivalence", left, center, right))


def main():
    source = Path(__file__).with_name("manuscript.typ").read_text(encoding="utf-8")
    cyclic_certificate(source)
    direct_controls()
    marker = source.index("[*Max. sweeps*]")
    table = source[marker:source.index("])", marker) + 1]
    numbers = [int(v.replace(",", "")) for v in re.findall(r'\[([\d,]+)\]', table)]
    if len(numbers) != 42:
        raise ValueError("Expected seven rows with six fields in the manuscript")
    table_total = 0
    all_total = 0
    for i, n in enumerate(range(3, 28, 3)):
        row = basin_row(n)
        all_total += row[1]
        if n <= 21:
            if row != numbers[6 * i:6 * i + 6]:
                raise ValueError(("Different from manuscript", row))
            table_total += row[1]
        print(f"n={n}: {row[1]:,} starts, basins {row[2:5]}, maximum {row[5]} sweeps.", flush=True)
    if f"{table_total:,}" not in source:
        raise ValueError(("Manuscript total", table_total))
    print(f"All manuscript rows matched ({table_total:,} starts).")
    print(f"Symbolic coverage through n=27: {all_total:,} starts.")


if __name__ == "__main__":
    main()
