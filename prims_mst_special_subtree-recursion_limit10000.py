#!/bin/python3

import math
import os
import random
import re
import sys

sys.setrecursionlimit(10000)


#
# Complete the 'prims' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER n
#  2. 2D_INTEGER_ARRAY edges
#  3. INTEGER start
#

def prims(n, edges, start):
    # Write your code here
    # BE VAN ALLITVA AZ ELEJEN - sys.setrecursionlimit(10000)
    # hasonlo a dijkstra algoritmushoz, csak itt a kozvetlen elerest nezzuk a bevettekhez kepest
    # a bemeneti edges nem adjacency list, csupan eleket jelol
    # adjacency list a bevettek gyorsabb neighbour detecting-je miatt
    szomszedsagi_lista = {i: [] for i in range(1, n + 1)}
    for u, v, w in edges:
        szomszedsagi_lista[u].append((w, v))
        szomszedsagi_lista[v].append((w, u))
    mst_weight = 0
    # az mst-t magat nem taroljuk, mert a feladatnak felesleges
    visited = set()

    def recursive_prims(current):
        visited.add(current)
        min_edge = (float("inf"), -1)
        nonlocal mst_weight

        for csucs in visited:
            for w, v in szomszedsagi_lista[csucs]:
                if v not in visited and w < min_edge[0]:
                    min_edge = (w, v)

        # elfogytak
        if min_edge[0] == float("inf"):
            return mst_weight

        # nem fogytak el
        mst_weight += min_edge[0]
        return recursive_prims(min_edge[1])

    # minimum spanning tree osszsuly
    return recursive_prims(start)


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    m = int(first_multiple_input[1])

    edges = []

    for _ in range(m):
        edges.append(list(map(int, input().rstrip().split())))

    start = int(input().strip())

    result = prims(n, edges, start)

    fptr.write(str(result) + '\n')

    fptr.close()

