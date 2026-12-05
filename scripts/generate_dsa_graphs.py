
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUTS = [
    ROOT / "resources/dsa/learning-materials/graphs.json",
    ROOT / "frontend/public/data/dsa/learning-materials/graphs.json",
]


def make_lesson(sequence, title, difficulty, explanation, key_points,
                pseudocode, example, java, python, c,
                time_complexity, space_complexity, mistakes):
    return {
        "lessonId": f"GRAPHS_{sequence:03}",
        "title": title,
        "sequence": sequence,
        "difficulty": difficulty,
        "explanation": explanation,
        "keyPoints": key_points,
        "pseudocode": pseudocode,
        "example": example,
        "implementations": {
            "Java": {"explanation": "Java implementation", "code": java},
            "Python": {"explanation": "Python implementation", "code": python},
            "C": {"explanation": "C implementation", "code": c}
        },
        "complexity": {
            "time": time_complexity,
            "space": space_complexity
        },
        "commonMistakes": mistakes
    }


lessons = [

    make_lesson(
        1,
        "Graph Fundamentals and Representations",
        "Easy",
        "A graph is a non-linear data structure made of vertices (nodes) "
        "and edges (connections). Graphs can be directed or undirected, "
        "weighted or unweighted. Common representations include adjacency "
        "matrices and adjacency lists.",
        [
            "Vertices represent objects or nodes.",
            "Edges represent connections between vertices.",
            "An undirected edge works in both directions.",
            "A directed edge has a specific direction.",
            "An adjacency matrix uses O(V squared) space.",
            "An adjacency list stores the neighbours of each vertex."
        ],
        "Create one list for every vertex.\n"
        "For each edge (u, v):\n"
        "Add v to the adjacency list of u.\n"
        "If the graph is undirected, also add u to the list of v.",
        "For an undirected graph with edges (0,1), (0,2), and (1,2), "
        "vertex 0 has neighbours 1 and 2.",
        """import java.util.*;

public class Main {
    public static void main(String[] args) {
        int vertices = 3;
        List<List<Integer>> graph = new ArrayList<>();

        for (int i = 0; i < vertices; i++)
            graph.add(new ArrayList<>());

        int[][] edges = {{0, 1}, {0, 2}, {1, 2}};

        for (int[] edge : edges) {
            int u = edge[0], v = edge[1];
            graph.get(u).add(v);
            graph.get(v).add(u);
        }

        System.out.println(graph);
    }
}""",
        """vertices = 3
graph = [[] for _ in range(vertices)]

edges = [(0, 1), (0, 2), (1, 2)]

for u, v in edges:
    graph[u].append(v)
    graph[v].append(u)

print(graph)""",
        """#include <stdio.h>

int main(void) {
    int graph[3][3] = {0};
    int edges[][2] = {{0, 1}, {0, 2}, {1, 2}};
    int edgeCount = 3;

    for (int i = 0; i < edgeCount; i++) {
        int u = edges[i][0];
        int v = edges[i][1];
        graph[u][v] = 1;
        graph[v][u] = 1;
    }

    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++)
            printf("%d ", graph[i][j]);
        printf("\\n");
    }

    return 0;
}""",
        "O(V + E) to build an adjacency list; O(V squared) for an adjacency matrix.",
        "Adjacency list: O(V + E). Adjacency matrix: O(V squared).",
        [
            "Adding an undirected edge in only one direction.",
            "Confusing vertices with edges.",
            "Using an adjacency matrix when a sparse graph would be better represented by a list."
        ]
    ),

    make_lesson(
        2,
        "Breadth First Search (BFS)",
        "Easy",
        "Breadth First Search visits graph vertices level by level. "
        "It uses a queue and a visited array or set to avoid visiting "
        "the same vertex repeatedly. BFS can find shortest paths in "
        "an unweighted graph.",
        [
            "BFS uses a queue.",
            "Mark a vertex visited when it is enqueued.",
            "Visit all immediate neighbours before moving to the next level.",
            "For an adjacency list, time complexity is O(V + E).",
            "BFS finds shortest paths by number of edges in unweighted graphs."
        ],
        "Mark the starting vertex visited.\n"
        "Add it to the queue.\n"
        "While the queue is not empty:\n"
        "Remove the front vertex and process it.\n"
        "For each unvisited neighbour:\n"
        "Mark it visited and enqueue it.",
        "For edges (0,1), (0,2), (1,3), and (2,4), BFS starting at 0 "
        "can visit 0, 1, 2, 3, 4.",
        """import java.util.*;

public class Main {
    static void bfs(List<List<Integer>> graph, int start) {
        boolean[] visited = new boolean[graph.size()];
        Queue<Integer> queue = new LinkedList<>();

        visited[start] = true;
        queue.add(start);

        while (!queue.isEmpty()) {
            int u = queue.poll();
            System.out.print(u + " ");

            for (int v : graph.get(u)) {
                if (!visited[v]) {
                    visited[v] = true;
                    queue.add(v);
                }
            }
        }
    }

    public static void main(String[] args) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < 5; i++)
            graph.add(new ArrayList<>());

        int[][] edges = {{0, 1}, {0, 2}, {1, 3}, {2, 4}};
        for (int[] e : edges) {
            graph.get(e[0]).add(e[1]);
            graph.get(e[1]).add(e[0]);
        }

        bfs(graph, 0);
    }
}""",
        """from collections import deque

def bfs(graph, start):
    visited = {start}
    queue = deque([start])

    while queue:
        u = queue.popleft()
        print(u, end=" ")

        for v in graph[u]:
            if v not in visited:
                visited.add(v)
                queue.append(v)


graph = [[1, 2], [0, 3], [0, 4], [1], [2]]
bfs(graph, 0)""",
        """#include <stdio.h>

void bfs(int graph[5][5], int start) {
    int visited[5] = {0};
    int queue[5];
    int front = 0, rear = 0;

    visited[start] = 1;
    queue[rear++] = start;

    while (front < rear) {
        int u = queue[front++];
        printf("%d ", u);

        for (int v = 0; v < 5; v++) {
            if (graph[u][v] && !visited[v]) {
                visited[v] = 1;
                queue[rear++] = v;
            }
        }
    }
}

int main(void) {
    int graph[5][5] = {0};
    int edges[][2] = {{0, 1}, {0, 2}, {1, 3}, {2, 4}};

    for (int i = 0; i < 4; i++) {
        int u = edges[i][0], v = edges[i][1];
        graph[u][v] = 1;
        graph[v][u] = 1;
    }

    bfs(graph, 0);
    return 0;
}""",
        "O(V + E) with an adjacency list; O(V squared) with an adjacency matrix.",
        "O(V) for the visited structure and queue.",
        [
            "Forgetting to mark a vertex visited.",
            "Marking vertices only after removing them from the queue, causing duplicates.",
            "Using a stack instead of a queue for BFS.",
            "Assuming BFS visits disconnected components automatically."
        ]
    ),

    make_lesson(
        3,
        "Depth First Search (DFS)",
        "Easy",
        "Depth First Search explores one path as deeply as possible before "
        "backtracking. It can be implemented recursively or with an explicit "
        "stack. A visited structure prevents repeated visits and infinite "
        "traversal through cycles.",
        [
            "DFS explores deeply before backtracking.",
            "DFS can use recursion or a stack.",
            "Mark vertices visited before exploring their neighbours.",
            "Time complexity is O(V + E) with an adjacency list.",
            "DFS is useful for connected components and cycle-related problems."
        ],
        "Mark the current vertex visited.\n"
        "Process the current vertex.\n"
        "For every unvisited neighbour:\n"
        "Recursively perform DFS on that neighbour.",
        "Starting DFS at vertex 0 in a graph with edges "
        "(0,1), (0,2), (1,3), and (2,4) may produce 0, 1, 3, 2, 4.",
        """import java.util.*;

public class Main {
    static void dfs(List<List<Integer>> graph,
                    boolean[] visited, int u) {
        visited[u] = true;
        System.out.print(u + " ");

        for (int v : graph.get(u)) {
            if (!visited[v])
                dfs(graph, visited, v);
        }
    }

    public static void main(String[] args) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < 5; i++)
            graph.add(new ArrayList<>());

        int[][] edges = {{0, 1}, {0, 2}, {1, 3}, {2, 4}};
        for (int[] e : edges) {
            graph.get(e[0]).add(e[1]);
            graph.get(e[1]).add(e[0]);
        }

        dfs(graph, new boolean[5], 0);
    }
}""",
        """def dfs(graph, u, visited):
    visited.add(u)
    print(u, end=" ")

    for v in graph[u]:
        if v not in visited:
            dfs(graph, v, visited)


graph = [[1, 2], [0, 3], [0, 4], [1], [2]]
dfs(graph, 0, set())""",
        """#include <stdio.h>

void dfs(int graph[5][5], int u, int visited[5]) {
    visited[u] = 1;
    printf("%d ", u);

    for (int v = 0; v < 5; v++) {
        if (graph[u][v] && !visited[v])
            dfs(graph, v, visited);
    }
}

int main(void) {
    int graph[5][5] = {0};
    int visited[5] = {0};
    int edges[][2] = {{0, 1}, {0, 2}, {1, 3}, {2, 4}};

    for (int i = 0; i < 4; i++) {
        int u = edges[i][0], v = edges[i][1];
        graph[u][v] = 1;
        graph[v][u] = 1;
    }

    dfs(graph, 0, visited);
    return 0;
}""",
        "O(V + E) with an adjacency list; O(V squared) with an adjacency matrix.",
        "O(V) for visited data and recursion or stack space.",
        [
            "Forgetting to track visited vertices.",
            "Confusing DFS with BFS.",
            "Assuming traversal order is identical for every adjacency ordering.",
            "Ignoring recursion depth on very large graphs."
        ]
    ),

    make_lesson(
        4,
        "Cycle Detection in Graphs",
        "Medium",
        "A cycle is a path that starts and ends at the same vertex without "
        "repeating other vertices. In an undirected graph, DFS can detect a "
        "cycle by finding a visited neighbour that is not the current "
        "vertex's parent. In a directed graph, a recursion-stack or "
        "three-colour method is commonly used.",
        [
            "A cycle returns to an already visited vertex.",
            "For an undirected graph, ignore the parent edge.",
            "A visited neighbour other than the parent indicates a cycle.",
            "Directed graphs need a different cycle-detection rule.",
            "DFS-based cycle detection takes O(V + E)."
        ],
        "For an undirected graph:\n"
        "Run DFS from each unvisited vertex.\n"
        "Pass the parent vertex to each recursive call.\n"
        "If a visited neighbour is not the parent, report a cycle.",
        "Edges (0,1), (1,2), and (2,0) form a cycle. "
        "The edge from 2 back to 0 reaches a visited vertex "
        "that is not the parent of 2.",
        """import java.util.*;

public class Main {
    static boolean hasCycle(List<List<Integer>> graph,
                            int u, int parent, boolean[] visited) {
        visited[u] = true;

        for (int v : graph.get(u)) {
            if (!visited[v]) {
                if (hasCycle(graph, v, u, visited))
                    return true;
            } else if (v != parent) {
                return true;
            }
        }
        return false;
    }

    public static void main(String[] args) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < 3; i++)
            graph.add(new ArrayList<>());

        int[][] edges = {{0, 1}, {1, 2}, {2, 0}};
        for (int[] e : edges) {
            graph.get(e[0]).add(e[1]);
            graph.get(e[1]).add(e[0]);
        }

        boolean[] visited = new boolean[3];
        boolean cycle = false;

        for (int i = 0; i < 3; i++) {
            if (!visited[i] &&
                hasCycle(graph, i, -1, visited)) {
                cycle = true;
                break;
            }
        }

        System.out.println(cycle ? "Cycle found" : "No cycle");
    }
}""",
        """def has_cycle(graph):
    visited = set()

    def dfs(u, parent):
        visited.add(u)

        for v in graph[u]:
            if v not in visited:
                if dfs(v, u):
                    return True
            elif v != parent:
                return True

        return False

    for u in range(len(graph)):
        if u not in visited and dfs(u, -1):
            return True

    return False


graph = [[1, 2], [0, 2], [1, 0]]
print("Cycle found" if has_cycle(graph) else "No cycle")""",
        """#include <stdio.h>

int dfs(int graph[3][3], int u, int parent, int visited[3]) {
    visited[u] = 1;

    for (int v = 0; v < 3; v++) {
        if (!graph[u][v])
            continue;

        if (!visited[v]) {
            if (dfs(graph, v, u, visited))
                return 1;
        } else if (v != parent) {
            return 1;
        }
    }

    return 0;
}

int main(void) {
    int graph[3][3] = {0};
    int edges[][2] = {{0, 1}, {1, 2}, {2, 0}};
    int visited[3] = {0};

    for (int i = 0; i < 3; i++) {
        int u = edges[i][0], v = edges[i][1];
        graph[u][v] = 1;
        graph[v][u] = 1;
    }

    int cycle = 0;
    for (int i = 0; i < 3; i++) {
        if (!visited[i] && dfs(graph, i, -1, visited)) {
            cycle = 1;
            break;
        }
    }

    printf("%s\\n", cycle ? "Cycle found" : "No cycle");
    return 0;
}""",
        "O(V + E) with an adjacency list.",
        "O(V) for visited data and recursion stack.",
        [
            "Treating the parent edge as a cycle in an undirected graph.",
            "Using the undirected parent rule for directed graphs.",
            "Checking only the component containing vertex 0.",
            "Forgetting disconnected components."
        ]
    ),

    make_lesson(
        5,
        "Topological Sorting",
        "Medium",
        "Topological sorting is a linear ordering of vertices in a directed "
        "acyclic graph (DAG), such that for every directed edge u to v, "
        "u appears before v. Kahn's algorithm uses indegrees and a queue.",
        [
            "Topological sorting applies only to directed acyclic graphs.",
            "Indegree is the number of incoming edges.",
            "Start with all vertices having indegree zero.",
            "Remove a vertex and reduce the indegree of its neighbours.",
            "If fewer than V vertices are processed, the graph has a cycle."
        ],
        "Calculate indegree for every vertex.\n"
        "Enqueue every vertex with indegree zero.\n"
        "While the queue is not empty:\n"
        "Remove a vertex and add it to the result.\n"
        "Decrease the indegree of each outgoing neighbour.\n"
        "Enqueue neighbours whose indegree becomes zero.",
        "For edges 5->2, 5->0, 4->0, 4->1, 2->3, and 3->1, "
        "a valid topological order is 4, 5, 2, 3, 1, 0.",
        """import java.util.*;

public class Main {
    static void topologicalSort(List<List<Integer>> graph) {
        int n = graph.size();
        int[] indegree = new int[n];

        for (int u = 0; u < n; u++)
            for (int v : graph.get(u))
                indegree[v]++;

        Queue<Integer> queue = new LinkedList<>();
        for (int i = 0; i < n; i++)
            if (indegree[i] == 0)
                queue.add(i);

        List<Integer> order = new ArrayList<>();

        while (!queue.isEmpty()) {
            int u = queue.poll();
            order.add(u);

            for (int v : graph.get(u)) {
                indegree[v]--;
                if (indegree[v] == 0)
                    queue.add(v);
            }
        }

        if (order.size() != n)
            System.out.println("Graph contains a cycle");
        else
            System.out.println(order);
    }

    public static void main(String[] args) {
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < 6; i++)
            graph.add(new ArrayList<>());

        int[][] edges = {
            {5, 2}, {5, 0}, {4, 0},
            {4, 1}, {2, 3}, {3, 1}
        };

        for (int[] e : edges)
            graph.get(e[0]).add(e[1]);

        topologicalSort(graph);
    }
}""",
        """from collections import deque

def topological_sort(graph):
    n = len(graph)
    indegree = [0] * n

    for u in range(n):
        for v in graph[u]:
            indegree[v] += 1

    queue = deque(
        i for i in range(n) if indegree[i] == 0
    )
    order = []

    while queue:
        u = queue.popleft()
        order.append(u)

        for v in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

    if len(order) != n:
        return None
    return order


graph = [
    [], [], [3], [1], [0, 1], [2, 0]
]
print(topological_sort(graph))""",
        """#include <stdio.h>

int main(void) {
    int graph[6][6] = {0};
    int indegree[6] = {0};
    int queue[6], front = 0, rear = 0;
    int order[6], count = 0;

    int edges[][2] = {
        {5, 2}, {5, 0}, {4, 0},
        {4, 1}, {2, 3}, {3, 1}
    };

    for (int i = 0; i < 6; i++) {
        int u = edges[i][0], v = edges[i][1];
        graph[u][v] = 1;
        indegree[v]++;
    }

    for (int i = 0; i < 6; i++)
        if (indegree[i] == 0)
            queue[rear++] = i;

    while (front < rear) {
        int u = queue[front++];
        order[count++] = u;

        for (int v = 0; v < 6; v++) {
            if (graph[u][v]) {
                indegree[v]--;
                if (indegree[v] == 0)
                    queue[rear++] = v;
            }
        }
    }

    if (count != 6) {
        printf("Graph contains a cycle\\n");
    } else {
        for (int i = 0; i < count; i++)
            printf("%d ", order[i]);
    }

    return 0;
}""",
        "O(V + E) with an adjacency list.",
        "O(V) for indegrees, queue, and result.",
        [
            "Applying topological sorting to an undirected graph.",
            "Forgetting to calculate indegrees.",
            "Assuming a DAG has only one valid ordering.",
            "Failing to detect a cycle when fewer than V vertices are processed."
        ]
    ),

    make_lesson(
        6,
        "Dijkstra's Shortest Path Algorithm",
        "Hard",
        "Dijkstra's algorithm finds shortest distances from a source vertex "
        "to all other vertices in a weighted graph with non-negative edge "
        "weights. It repeatedly selects the unprocessed vertex with the "
        "smallest known distance and relaxes its outgoing edges.",
        [
            "Dijkstra requires non-negative edge weights.",
            "Initialize source distance to zero and others to infinity.",
            "Relax an edge when a shorter distance is found.",
            "A priority queue improves efficiency.",
            "With an adjacency list and binary heap, complexity is O((V + E) log V)."
        ],
        "Set all distances to infinity.\n"
        "Set source distance to zero.\n"
        "Add (0, source) to a min-priority queue.\n"
        "While the queue is not empty:\n"
        "Remove the pair with the smallest distance.\n"
        "For each outgoing edge, calculate a new distance.\n"
        "If it is smaller, update the distance and add the pair.",
        "For edges 0->1 with weight 4, 0->2 with weight 1, "
        "and 2->1 with weight 2, the shortest distance from 0 to 1 "
        "is 3 through vertex 2.",
        """import java.util.*;

public class Main {
    static void dijkstra(List<List<int[]>> graph, int source) {
        int n = graph.size();
        int[] dist = new int[n];
        Arrays.fill(dist, Integer.MAX_VALUE);
        dist[source] = 0;

        PriorityQueue<int[]> pq = new PriorityQueue<>(
            Comparator.comparingInt(a -> a[0])
        );
        pq.add(new int[]{0, source});

        while (!pq.isEmpty()) {
            int[] current = pq.poll();
            int d = current[0];
            int u = current[1];

            if (d != dist[u])
                continue;

            for (int[] edge : graph.get(u)) {
                int v = edge[0];
                int weight = edge[1];

                if (d + weight < dist[v]) {
                    dist[v] = d + weight;
                    pq.add(new int[]{dist[v], v});
                }
            }
        }

        System.out.println(Arrays.toString(dist));
    }

    public static void main(String[] args) {
        List<List<int[]>> graph = new ArrayList<>();
        for (int i = 0; i < 3; i++)
            graph.add(new ArrayList<>());

        graph.get(0).add(new int[]{1, 4});
        graph.get(0).add(new int[]{2, 1});
        graph.get(2).add(new int[]{1, 2});

        dijkstra(graph, 0);
    }
}""",
        """import heapq

def dijkstra(graph, source):
    n = len(graph)
    dist = [float("inf")] * n
    dist[source] = 0

    pq = [(0, source)]

    while pq:
        d, u = heapq.heappop(pq)

        if d != dist[u]:
            continue

        for v, weight in graph[u]:
            new_dist = d + weight

            if new_dist < dist[v]:
                dist[v] = new_dist
                heapq.heappush(pq, (new_dist, v))

    return dist


graph = [
    [(1, 4), (2, 1)],
    [],
    [(1, 2)]
]

print(dijkstra(graph, 0))""",
        """#include <stdio.h>
#include <limits.h>

#define V 3

int main(void) {
    int graph[V][V] = {
        {0, 4, 1},
        {0, 0, 0},
        {0, 2, 0}
    };

    int dist[V];
    int visited[V] = {0};

    for (int i = 0; i < V; i++)
        dist[i] = INT_MAX;

    dist[0] = 0;

    for (int count = 0; count < V - 1; count++) {
        int u = -1;

        for (int i = 0; i < V; i++) {
            if (!visited[i] &&
                (u == -1 || dist[i] < dist[u]))
                u = i;
        }

        if (u == -1 || dist[u] == INT_MAX)
            break;

        visited[u] = 1;

        for (int v = 0; v < V; v++) {
            if (!visited[v] && graph[u][v] > 0 &&
                dist[u] <= INT_MAX - graph[u][v] &&
                dist[u] + graph[u][v] < dist[v]) {
                dist[v] = dist[u] + graph[u][v];
            }
        }
    }

    for (int i = 0; i < V; i++) {
        if (dist[i] == INT_MAX)
            printf("INF ");
        else
            printf("%d ", dist[i]);
    }

    return 0;
}""",
        "O((V + E) log V) with an adjacency list and binary heap; "
        "O(V squared) in the simple adjacency-matrix implementation.",
        "O(V) for distances, visited data, and priority queue, "
        "excluding graph storage.",
        [
            "Using Dijkstra with negative edge weights.",
            "Forgetting to skip outdated priority queue entries.",
            "Not initializing unreachable vertices to infinity.",
            "Confusing edge weight with the number of edges."
        ]
    )
]


data = {
    "topicId": "DSA_GRAPHS",
    "topicSlug": "graphs",
    "topicName": "Graphs",
    "lessons": lessons
}

for output_path in OUTPUTS:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8"
    )
    print(f"CREATED: {output_path}")

print(f"\nTotal lessons: {len(lessons)}")
print("Languages: Java, Python, C")
print("GRAPHS LEARNING MATERIALS GENERATED")
