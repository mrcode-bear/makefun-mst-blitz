import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as fh:
    data = list(map(int, fh.read().split()))

n, m = data[0], data[1]
edges = [(data[i + 2], data[i], data[i + 1]) for i in range(2, 2 + 3 * m, 3)]
edges.sort()

parent = list(range(n))
size = [1] * n


def find(x):
    root = x
    while parent[root] != root:
        root = parent[root]
    while parent[x] != root:
        parent[x], x = root, parent[x]
    return root


total = 0
taken = 0
need = n - 1
for w, u, v in edges:
    ru, rv = find(u), find(v)
    if ru != rv:
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            break

answer = total if taken == max(need, 0) else -1
with open("/output/" + name[:-2] + "out", "w") as fh:
    fh.write(str(answer) + "\n")
