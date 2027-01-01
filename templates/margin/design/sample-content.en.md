---
template: margin
lang: en
dir: ltr
course: Algorithm Design (CS 302)
session: Session 07
date: November 9, 2026
reading: CLRS, 4th ed., Ch. 22 (pp. 620–627)
---

# Dijkstra's Algorithm and Shortest Paths in Weighted Graphs

**Essential Question:** How does Dijkstra's algorithm guarantee shortest paths from a single source by greedily settling the closest unvisited vertex, and why does even a single negative edge weight break that guarantee?

Throughout this session, assume a weighted directed graph $G = (V, E)$ with non-negative edge weights $w(u, v) \ge 0$ and source vertex $s \in V$. For each vertex $v$, $d[v]$ stores the current shortest-path estimate from $s$, and $\pi[v]$ records the predecessor on the shortest-path tree.

---

## 01 · Problem Setup & Relaxation

<!-- CUE_QUESTIONS
- What is the core precondition on edge weights for Dijkstra's algorithm?
- When exactly does edge relaxation update d[v] and π[v]?
- How are d[v] and π[v] initialized before the main loop starts?
-->

In the single-source shortest-paths problem, the goal is to find the ==minimum total path weight== from source $s$ to every reachable vertex $v \in V$ [Source: CLRS, §22.1, p. 606]. Before the search begins, we initialize $d[s] = 0$, and for every other vertex set $d[v] = \infty$ and $\pi[v] = \text{NIL}$.

During execution, the algorithm repeatedly asks: does reaching $u$ and then traversing edge $(u, v)$ yield a shorter path to $v$? Testing and applying this improvement is called **edge relaxation**.

> [!FORMULA] Edge Relaxation Rule
> `if d[u] + w(u, v) < d[v]:  d[v] = d[u] + w(u, v),  π[v] = u`
>
> Here $d[u]$ is the current distance estimate from $s$ to $u$, $w(u, v) \ge 0$ is the weight of directed edge $(u, v)$, and $\pi[v]$ is the predecessor of $v$ on the best path found so far.

> [!TIP] Recall heuristic · FIFO queue or priority queue?
> When every edge has equal weight (weight 1), breadth-first search (`BFS`) with a standard FIFO queue suffices in $O(V + E)$ time. As soon as edge weights differ, swapping the FIFO queue for a **min-priority queue** turns `BFS` into Dijkstra's algorithm.

---

## 02 · Greedy Invariant & Settled Set

<!-- CUE_QUESTIONS
- What distinguishes the settled set S from the priority queue Q at each step?
- Why is d[u] guaranteed to equal the true shortest distance when u is popped?
- Why does a 4-edge path beat a 2-edge path in Figure 1?
-->

Dijkstra's algorithm maintains two disjoint sets of vertices: the settled set $S$, whose true shortest-path distances are finalized, and the min-priority queue $Q$, holding all remaining vertices keyed by $d[u]$. In each iteration, the algorithm extracts vertex $u$ with the smallest $d[u]$ from $Q$, adds $u$ to $S$, and relaxes all outgoing edges of $u$ [Source: CLRS, §22.3, p. 620].

> [!NOTE] Core invariant · Greedy settling property
> Whenever all edge weights are non-negative ($w(u, v) \ge 0$), at the moment vertex $u$ with minimum $d[u]$ is extracted from $Q$, ==$d[u] = \delta(s, u)$== holds exactly. No detour through remaining vertices in $Q$ can produce a smaller total distance, because appending non-negative edges can only maintain or increase path weight [Source: CLRS, Theorem 22.6].

> [!FIGURE] Figure 1 · 5-vertex weighted directed graph for tracing Dijkstra
> - Vertices: `S` (source), `A`, `B`, `C`, `T` (target).
> - Directed edges and weights: `S → A (4)`, `S → B (2)`, `B → A (1)`, `B → C (5)`, `A → C (2)`, `A → T (8)`, `C → T (1)`.
> - Highlighted shortest path: `S → B → A → C → T` with total weight **6** (beating the more direct `S → A → T` of weight **12**).
> - **Caption takeaway:** The shortest weighted path is not necessarily the fewest-hop path; Dijkstra minimizes total edge weight rather than edge count.

---

## 03 · Step-by-Step Trace & Code

<!-- CUE_QUESTIONS
- In Figure 1, why does d[A] drop from 4 to 3 after B is settled?
- How does lazy deletion work in a heapq implementation?
- Why push a new pair onto the heap instead of calling decrease-key?
-->

To see how estimates evolve in practice, we trace Figure 1 step by step and then write the standard binary-heap implementation in Python.

> [!EXAMPLE] Worked example · Tracing Dijkstra on Figure 1 from source S
> - **Init:** $d = \{S: 0,\; A: \infty,\; B: \infty,\; C: \infty,\; T: \infty\}$.
> - **Step 1 (pop $S$, $d=0$):** Relax $S \to A$ and $S \to B$; updates give $d[A] = 4$ ($\pi[A]=S$) and $d[B] = 2$ ($\pi[B]=S$).
> - **Step 2 (pop $B$, $d=2$):** Since $2 + 1 = 3 < 4$, update $d[A] = 3$ and $\pi[A] = B$; also set $d[C] = 2 + 5 = 7$ ($\pi[C]=B$).
> - **Step 3 (pop $A$, $d=3$):** Edge $A \to C$ gives $3 + 2 = 5 < 7$, so $d[C] = 5$ ($\pi[C]=A$); edge $A \to T$ sets $d[T] = 3 + 8 = 11$ ($\pi[T]=A$).
> - **Step 4 (pop $C$, $d=5$, then $T$, $d=6$):** Edge $C \to T$ gives $5 + 1 = 6 < 11$, so $d[T] = 6$ ($\pi[T]=C$). Following predecessors backward yields $S \to B \to A \to C \to T$ with total weight **6**.

Python's standard `heapq` module does not expose an in-place `decrease-key` operation. The idiomatic solution is to push the updated `(dist[v], v)` pair and discard outdated entries when they pop (==lazy deletion==):

```python
import heapq

def dijkstra(graph, start):
    dist = {v: float("inf") for v in graph}
    dist[start] = 0
    pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:          # skip stale heap entry
            continue
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist
```

---

## 04 · Complexity & Data Structures

<!-- CUE_QUESTIONS
- What is Dijkstra's runtime with a binary heap, and when does it beat an array?
- Which priority-queue structure is faster on a very dense graph (E ≈ V²)?
- What capability does Bellman–Ford provide that Dijkstra lacks?
-->

Dijkstra's runtime depends on how the priority queue implements three operations: build, extract-min ($|V|$ times), and decrease-key or push (at most $|E|$ times). The best choice depends on graph density—the ratio of $|E|$ to $|V|^2$ [Source: CLRS, §22.3, p. 625].

> [!FORMULA] Dijkstra Time Complexity
> `Binary heap: O((|V| + |E|) log |V|)   |   Unsorted array: O(|V|²)`
>
> On sparse graphs ($|E| = O(|V|)$), a binary heap cuts runtime to $O(|V|\log |V|)$; on dense graphs ($|E| = \Theta(|V|^2)$), a flat array avoids the $\log |V|$ factor.

**Table 1.** Comparison of single-source shortest-path algorithms and priority-queue structures [Source: CLRS, Ch. 22].

| Algorithm / Structure | Negative weights? | Time complexity | Best use case |
|---|---|---|---|
| `BFS` (FIFO queue) | No (unweighted) | $O(V + E)$ | Unweighted graphs |
| Dijkstra (flat array) | No ($w \ge 0$) | $O(V^2)$ | Dense graphs ($E \approx V^2$) |
| Dijkstra (binary heap) | No ($w \ge 0$) | $O((V + E)\log V)$ | Sparse graphs & general use |
| Bellman–Ford | Yes* | $O(VE)$ | Graphs with negative edges |

*Bellman–Ford also detects reachable negative-weight cycles.

---

## 05 · Boundaries & Negative Weights

<!-- CUE_QUESTIONS
- Why does Dijkstra return the wrong distance on a 3-vertex graph with a negative edge?
- What is the fastest algorithm if a graph has negative weights but no cycles (DAG)?
- Does adding a constant +C to every edge weight fix negative edges?
-->

A common misconception is that adding a large positive constant $+C$ to every edge weight eliminates negative edges without changing the answer. That trick is **invalid**: a path with $k$ edges increases in total weight by $k \cdot C$, unfairly penalizing multi-hop paths and altering which path is shortest.

> [!WARNING] Common pitfall · One negative edge breaks the settling invariant
> Consider three vertices with edges $S \to A$ (weight $4$), $S \to B$ (weight $5$), and $B \to A$ (weight $-3$). Dijkstra extracts and settles $A$ first at $d[A] = 4$; when $B$ is processed later, the shorter path $S \to B \to A$ of weight $5 + (-3) = 2$ either goes unapplied or violates the settled invariant. With negative weights, use **Bellman–Ford** ($O(VE)$) on general graphs, or relax edges in **topological order** ($O(V + E)$) on a directed acyclic graph (`DAG`) [Source: CLRS, §22.2–22.3].

---

## Summary

Dijkstra's algorithm maintains distance estimates $d[v]$ and greedily extracts the closest unsettled vertex from a min-priority queue, finalizing one vertex's shortest distance per step and relaxing its outgoing edges to improve neighbors. This guarantee relies strictly on non-negative edge weights ($w \ge 0$); even one negative edge can lower the true distance to a vertex already settled. In practice, use `BFS` for unweighted graphs, Dijkstra with a binary heap and lazy deletion for sparse non-negative graphs, and Bellman–Ford or topological relaxation (`DAG`) whenever negative weights appear.

### Write-In Recall Check (without looking back at the notes)

1) In the `heapq` implementation in Row 03, what exact role does `if d > dist[u]: continue` play? 2) If edge `C → T` in Figure 1 changes from weight `1` to `7`, what becomes the new shortest path from `S` to `T` and its total weight? *(Compare your written answer against Rows 03 and 04 afterward.)*

:::answer
:::

### End-of-Session Self-Check

- [ ] I folded the sheet along the seam and answered all 15 cue questions aloud without peeking.
- [ ] I can draw a 3-vertex counterexample showing why a negative edge breaks the greedy invariant.
- [ ] I can state when to choose `BFS`, Dijkstra (array vs. binary heap), or Bellman–Ford with their runtimes.
- [ ] Spaced review: ☐ 24 hours later (oral recall from cue column) · ☐ 7 days later (rewrite `dijkstra` from memory).
