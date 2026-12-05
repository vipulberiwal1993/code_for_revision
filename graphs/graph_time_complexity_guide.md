# Understanding DFS Time Complexity (Adjacency List)

Depth-First Search (DFS) implemented with an adjacency list runs in **$O(V + E)$** time, where $V$ is the number of vertices and $E$ is the number of edges in the graph.

---

## 1. Standard Implementation

To traverse the entire graph—including disconnected components—we maintain a `visited` set and initiate DFS from every unvisited vertex:

```python
def traverse_graph(graph):
    visited = set()

    def dfs(node):
        if node in visited:
            return

        visited.add(node)

        for neighbor in graph[node]:
            dfs(neighbor)

    for vertex in graph:
        if vertex not in visited:
            dfs(vertex)
```

---

## 2. Step-by-Step Time Complexity Breakdown

### A. Vertex Processing: $O(V)$
* Every vertex in `graph` is checked in the outer loop at most once ($O(V)$).
* Inside `dfs(node)`, `visited.add(node)` executes **at most once per vertex**.
* If `dfs(node)` is called again on an already-visited node (via another edge), the base case `if node in visited: return` exits in $O(1)$ average time.
* Even if a vertex is isolated (degree $0$, no edges), we still visit and mark it—accounting for the $V$ term.

### B. Edge Processing: $O(E)$
* The `for neighbor in graph[node]:` loop runs **only once** for each vertex (the single time it is added to `visited`).
* Across the entire traversal, the total number of loop iterations equals the sum of the lengths of all adjacency lists:

$$T_{\text{edges}} = \sum_{v \in V} \text{len}(\text{graph}[v]) = d_1 + d_2 + \dots + d_V$$

Depending on the graph type:
1. **Directed Graph:** Each directed edge $(u \to v)$ is stored once in `graph[u]`.
   $$T_{\text{edges}} = E = O(E)$$
2. **Undirected Graph:** Each undirected edge $\{u, v\}$ is stored twice—once in `graph[u]` and once in `graph[v]`.
   $$T_{\text{edges}} = 2E = O(E)$$

*(Note: Each neighbor check triggers a recursive `dfs(neighbor)` call, which either visits a new vertex or returns in $O(1)$ time, keeping the work per edge $O(1)$.)*

---

## 3. Combining the Terms: Why $O(V + E)$ Instead of $O(V \cdot E)$?

A common misconception is multiplying $V$ and $E$ because the `for neighbor` loop sits inside `dfs(node)`. However:
* The inner loop does **not** run $E$ times *per* vertex; it runs $\text{deg}(v)$ times for vertex $v$.
* Summing $\text{deg}(v)$ across all $V$ vertices yields $E$ (or $2E$), not $V \cdot E$.

$$T_{\text{total}} = O(V) + O(E) = \boxed{O(V + E)}$$

### Quick Intuition
* **$V$** = work done per vertex (checking and marking each node once).
* **$E$** = work done per edge (inspecting every connection in the adjacency lists).
* Because these are two separate, additive buckets of work, we add them together.

---

## 4. Important Edge Cases & Nuances

| Scenario | Time Complexity | Why? |
| :--- | :--- | :--- |
| **Full Graph Traversal** | $O(V + E)$ | Visits every vertex and inspects every adjacency list across all components. |
| **Single-Source Traversal** (`dfs(start)`) | $O(V_{\text{reach}} + E_{\text{reach}})$ | Only visits vertices and edges reachable from `start` ($V_{\text{reach}} \le V$, $E_{\text{reach}} \le E$). |
| **Sparse Graph** ($E \approx V$) | $O(V)$ | $V$ and $E$ are on the same order of magnitude. |
| **Dense Graph** ($E \approx V^2$) | $O(V^2)$ | The $E$ term dominates $V$. |

---

## 5. Space Complexity: $O(V)$

* **`visited` set:** Stores up to $V$ vertices $\implies O(V)$.
* **Recursion call stack:** In the worst case (e.g., a linear chain/path graph of length $V$), recursion goes $V$ levels deep $\implies O(V)$.
* **Total auxiliary space:** $O(V)$ (excluding the $O(V + E)$ space used to store the graph itself).