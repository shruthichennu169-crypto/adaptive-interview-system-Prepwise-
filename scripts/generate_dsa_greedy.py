
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUTS = [
    ROOT / "resources/dsa/learning-materials/greedy.json",
    ROOT / "frontend/public/data/dsa/learning-materials/greedy.json",
]


def make_lesson(sequence, title, difficulty, explanation, key_points,
                pseudocode, example, java, python, c,
                time_complexity, space_complexity, mistakes):
    return {
        "lessonId": f"GREEDY_{sequence:03}",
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
        "Greedy Algorithm Fundamentals",
        "Easy",
        "A greedy algorithm builds a solution step by step by choosing "
        "the option that looks best at the current step. It does not "
        "usually reconsider earlier choices. Greedy methods work correctly "
        "only when the problem has suitable properties, such as the "
        "greedy-choice property and optimal substructure.",
        [
            "A greedy choice is made at each step.",
            "A locally optimal choice may or may not give a global optimum.",
            "Greedy algorithms are often simple and efficient.",
            "Correctness must be justified for each problem.",
            "Common examples include activity selection and minimum spanning trees."
        ],
        "Start with an empty solution.\n"
        "While the solution is incomplete:\n"
        "Choose the best available valid option.\n"
        "Add it to the solution.\n"
        "Update the remaining choices.",
        "For coin denominations [10, 5, 1], making 18 using the largest "
        "available denomination gives 10 + 5 + 1 + 1 + 1. "
        "This example works for these denominations, but greedy coin "
        "selection does not work for every coin system.",
        """public class Main {
    static int greedyCoins(int[] coins, int amount) {
        int count = 0;

        for (int coin : coins) {
            count += amount / coin;
            amount %= coin;
        }

        return amount == 0 ? count : -1;
    }

    public static void main(String[] args) {
        int[] coins = {10, 5, 1};
        System.out.println(greedyCoins(coins, 18));
    }
}""",
        """def greedy_coins(coins, amount):
    count = 0

    for coin in coins:
        count += amount // coin
        amount %= coin

    return count if amount == 0 else -1


print(greedy_coins([10, 5, 1], 18))""",
        """#include <stdio.h>

int greedyCoins(int coins[], int n, int amount) {
    int count = 0;

    for (int i = 0; i < n; i++) {
        count += amount / coins[i];
        amount %= coins[i];
    }

    return amount == 0 ? count : -1;
}

int main(void) {
    int coins[] = {10, 5, 1};
    printf("%d\\n", greedyCoins(coins, 3, 18));
    return 0;
}""",
        "O(n) for n coin denominations in this example.",
        "O(1) auxiliary space.",
        [
            "Assuming every greedy choice leads to an optimal answer.",
            "Ignoring the problem's constraints.",
            "Using greedy coin selection for arbitrary denominations without proof.",
            "Forgetting to check whether the amount can be formed."
        ]
    ),

    make_lesson(
        2,
        "Activity Selection Problem",
        "Easy",
        "The activity selection problem asks us to choose the maximum "
        "number of non-overlapping activities. Each activity has a start "
        "and finish time. A standard greedy strategy sorts activities by "
        "finish time and repeatedly selects the next compatible activity.",
        [
            "Sort activities by increasing finish time.",
            "Select the activity that finishes earliest.",
            "Select the next activity whose start time is at least the last selected finish time.",
            "The standard algorithm takes O(n log n) including sorting.",
            "The greedy strategy is optimal for this problem."
        ],
        "Sort activities by finish time.\n"
        "Select the first activity.\n"
        "Set its finish time as the current finish.\n"
        "For each remaining activity:\n"
        "If its start time is at least the current finish:\n"
        "Select it and update the current finish.",
        "Activities (1,2), (3,4), (0,6), (5,7), and (8,9) "
        "can be represented by start and finish times. "
        "Selecting by earliest finish gives (1,2), (3,4), (5,7), (8,9).",
        """import java.util.*;

public class Main {
    static int selectActivities(int[] start, int[] finish) {
        int n = start.length;
        Integer[] order = new Integer[n];

        for (int i = 0; i < n; i++)
            order[i] = i;

        Arrays.sort(order,
            Comparator.comparingInt(i -> finish[i]));

        int count = 0;
        int lastFinish = Integer.MIN_VALUE;

        for (int i : order) {
            if (start[i] >= lastFinish) {
                count++;
                lastFinish = finish[i];
            }
        }

        return count;
    }

    public static void main(String[] args) {
        int[] start = {1, 3, 0, 5, 8};
        int[] finish = {2, 4, 6, 7, 9};

        System.out.println(selectActivities(start, finish));
    }
}""",
        """def select_activities(start, finish):
    activities = sorted(
        zip(finish, start),
        key=lambda activity: activity[0]
    )

    count = 0
    last_finish = float("-inf")

    for end, begin in activities:
        if begin >= last_finish:
            count += 1
            last_finish = end

    return count


start = [1, 3, 0, 5, 8]
finish = [2, 4, 6, 7, 9]
print(select_activities(start, finish))""",
        """#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int start;
    int finish;
} Activity;

int compare(const void *a, const void *b) {
    const Activity *x = a;
    const Activity *y = b;
    return (x->finish > y->finish) -
           (x->finish < y->finish);
}

int selectActivities(Activity activities[], int n) {
    qsort(activities, n, sizeof(Activity), compare);

    int count = 0;
    int lastFinish = -1;

    for (int i = 0; i < n; i++) {
        if (activities[i].start >= lastFinish) {
            count++;
            lastFinish = activities[i].finish;
        }
    }

    return count;
}

int main(void) {
    Activity activities[] = {
        {1, 2}, {3, 4}, {0, 6}, {5, 7}, {8, 9}
    };

    printf("%d\\n", selectActivities(activities, 5));
    return 0;
}""",
        "O(n log n) including sorting; O(n) for selection after sorting.",
        "O(n) for storing the sorted activity order; O(1) selection state.",
        [
            "Sorting by start time instead of finish time.",
            "Selecting overlapping activities.",
            "Using greater than instead of greater than or equal when touching intervals are allowed.",
            "Assuming input is already sorted."
        ]
    ),

    make_lesson(
        3,
        "Fractional Knapsack Problem",
        "Medium",
        "In the fractional knapsack problem, items have weights and values. "
        "We can take fractions of items. The greedy strategy sorts items "
        "by value-to-weight ratio in descending order and takes as much "
        "as possible from the highest-ratio items first.",
        [
            "Fractions of items are allowed.",
            "Calculate value divided by weight for every item.",
            "Choose items in decreasing ratio order.",
            "Take a full item if it fits; otherwise take a fraction.",
            "This greedy strategy is optimal for fractional knapsack.",
            "It is not generally optimal for 0/1 knapsack."
        ],
        "Calculate value / weight for every item.\n"
        "Sort items by decreasing ratio.\n"
        "For each item:\n"
        "If it fits, take the full item.\n"
        "Otherwise, take the fraction that fits and stop.",
        "For weights [10, 20, 30], values [60, 100, 120], "
        "and capacity 50, the maximum value is 240 by taking "
        "the first two items and two-thirds of the third.",
        """import java.util.*;

public class Main {
    static double fractionalKnapsack(
        int[] weight, int[] value, int capacity) {

        int n = weight.length;
        Integer[] order = new Integer[n];

        for (int i = 0; i < n; i++)
            order[i] = i;

        Arrays.sort(order, (a, b) ->
            Double.compare(
                (double) value[b] / weight[b],
                (double) value[a] / weight[a]
            )
        );

        double total = 0;

        for (int i : order) {
            if (capacity == 0)
                break;

            int taken = Math.min(capacity, weight[i]);
            total += taken * ((double) value[i] / weight[i]);
            capacity -= taken;
        }

        return total;
    }

    public static void main(String[] args) {
        int[] weight = {10, 20, 30};
        int[] value = {60, 100, 120};

        System.out.println(
            fractionalKnapsack(weight, value, 50)
        );
    }
}""",
        """def fractional_knapsack(weights, values, capacity):
    items = sorted(
        zip(weights, values),
        key=lambda item: item[1] / item[0],
        reverse=True
    )

    total = 0.0

    for weight, value in items:
        if capacity == 0:
            break

        taken = min(capacity, weight)
        total += taken * (value / weight)
        capacity -= taken

    return total


weights = [10, 20, 30]
values = [60, 100, 120]
print(fractional_knapsack(weights, values, 50))""",
        """#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int weight;
    int value;
    double ratio;
} Item;

int compare(const void *a, const void *b) {
    double x = ((const Item *)a)->ratio;
    double y = ((const Item *)b)->ratio;

    if (x < y) return 1;
    if (x > y) return -1;
    return 0;
}

double fractionalKnapsack(Item items[], int n, int capacity) {
    for (int i = 0; i < n; i++)
        items[i].ratio =
            (double) items[i].value / items[i].weight;

    qsort(items, n, sizeof(Item), compare);

    double total = 0;

    for (int i = 0; i < n && capacity > 0; i++) {
        int taken = items[i].weight < capacity
                    ? items[i].weight : capacity;

        total += taken * items[i].ratio;
        capacity -= taken;
    }

    return total;
}

int main(void) {
    Item items[] = {{10, 60, 0}, {20, 100, 0}, {30, 120, 0}};

    printf("%.2f\\n", fractionalKnapsack(items, 3, 50));
    return 0;
}""",
        "O(n log n) for sorting items.",
        "O(n) for storing sorted items; O(1) additional selection state.",
        [
            "Sorting by weight instead of value-to-weight ratio.",
            "Using integer division for the ratio.",
            "Applying this greedy solution to 0/1 knapsack.",
            "Dividing by zero if an item has zero weight."
        ]
    ),

    make_lesson(
        4,
        "Minimum Number of Platforms",
        "Medium",
        "The minimum platforms problem asks for the minimum number of "
        "train platforms needed so that no train waits. A common greedy "
        "solution sorts arrival and departure times separately and "
        "uses two pointers to track overlapping trains.",
        [
            "Sort arrival times and departure times separately.",
            "An arrival needs a platform.",
            "A departure frees a platform.",
            "If arrival is earlier than or equal to the next departure, a new platform is needed.",
            "Otherwise, a platform is freed.",
            "The maximum number of simultaneous trains is the answer."
        ],
        "Sort arrival and departure arrays.\n"
        "Initialize platform count and maximum count to zero.\n"
        "Use pointers for next arrival and departure.\n"
        "If the next arrival occurs before or at the next departure:\n"
        "Increase platform count and move arrival pointer.\n"
        "Otherwise decrease platform count and move departure pointer.\n"
        "Track the maximum platform count.",
        "Arrivals [900, 940, 950, 1100] and departures "
        "[910, 1200, 1120, 1130] require 3 platforms at peak.",
        """import java.util.*;

public class Main {
    static int minimumPlatforms(int[] arrival, int[] departure) {
        Arrays.sort(arrival);
        Arrays.sort(departure);

        int i = 0, j = 0;
        int platforms = 0, answer = 0;
        int n = arrival.length;

        while (i < n && j < n) {
            if (arrival[i] <= departure[j]) {
                platforms++;
                answer = Math.max(answer, platforms);
                i++;
            } else {
                platforms--;
                j++;
            }
        }

        return answer;
    }

    public static void main(String[] args) {
        int[] arrival = {900, 940, 950, 1100};
        int[] departure = {910, 1200, 1120, 1130};

        System.out.println(
            minimumPlatforms(arrival, departure)
        );
    }
}""",
        """def minimum_platforms(arrival, departure):
    arrival.sort()
    departure.sort()

    i = j = 0
    platforms = answer = 0
    n = len(arrival)

    while i < n and j < n:
        if arrival[i] <= departure[j]:
            platforms += 1
            answer = max(answer, platforms)
            i += 1
        else:
            platforms -= 1
            j += 1

    return answer


arrival = [900, 940, 950, 1100]
departure = [910, 1200, 1120, 1130]
print(minimum_platforms(arrival, departure))""",
        """#include <stdio.h>
#include <stdlib.h>

int compare(const void *a, const void *b) {
    int x = *(const int *)a;
    int y = *(const int *)b;
    return (x > y) - (x < y);
}

int minimumPlatforms(int arrival[], int departure[], int n) {
    qsort(arrival, n, sizeof(int), compare);
    qsort(departure, n, sizeof(int), compare);

    int i = 0, j = 0;
    int platforms = 0, answer = 0;

    while (i < n && j < n) {
        if (arrival[i] <= departure[j]) {
            platforms++;
            if (platforms > answer)
                answer = platforms;
            i++;
        } else {
            platforms--;
            j++;
        }
    }

    return answer;
}

int main(void) {
    int arrival[] = {900, 940, 950, 1100};
    int departure[] = {910, 1200, 1120, 1130};

    printf("%d\\n", minimumPlatforms(arrival, departure, 4));
    return 0;
}""",
        "O(n log n) for sorting; O(n) for the two-pointer scan.",
        "O(1) auxiliary space for the scan, excluding sorting implementation details.",
        [
            "Not sorting both arrays.",
            "Decreasing platform count for an arrival.",
            "Ignoring the tie rule when arrival and departure times are equal.",
            "Assuming the input arrays are already sorted."
        ]
    ),

    make_lesson(
        5,
        "Job Sequencing with Deadlines",
        "Hard",
        "In job sequencing, each job has a deadline and a profit. Each job "
        "takes one unit of time. The goal is to maximize total profit by "
        "scheduling jobs before their deadlines. A common greedy strategy "
        "sorts jobs by descending profit and places each job in the latest "
        "available slot before its deadline.",
        [
            "Every job takes one time unit in the standard version.",
            "Each job has a deadline and a profit.",
            "Sort jobs by decreasing profit.",
            "Place each job in the latest free slot not exceeding its deadline.",
            "The goal is to maximize total profit."
        ],
        "Sort jobs by decreasing profit.\n"
        "Find the maximum deadline.\n"
        "Create empty time slots.\n"
        "For each job in sorted order:\n"
        "Search backward from its deadline.\n"
        "If a free slot exists, schedule the job and add its profit.",
        "Jobs A(deadline 2, profit 100), B(1, 19), "
        "C(2, 27), and D(1, 25). "
        "Scheduling A in slot 2 and C in slot 1 gives profit 127.",
        """import java.util.*;

public class Main {
    static class Job {
        int deadline, profit;

        Job(int deadline, int profit) {
            this.deadline = deadline;
            this.profit = profit;
        }
    }

    static int maxProfit(Job[] jobs) {
        Arrays.sort(jobs,
            (a, b) -> Integer.compare(b.profit, a.profit));

        int maxDeadline = 0;
        for (Job job : jobs)
            maxDeadline = Math.max(maxDeadline, job.deadline);

        int[] slots = new int[maxDeadline + 1];
        Arrays.fill(slots, -1);

        int total = 0;

        for (Job job : jobs) {
            for (int slot = Math.min(job.deadline, maxDeadline);
                 slot >= 1; slot--) {
                if (slots[slot] == -1) {
                    slots[slot] = 1;
                    total += job.profit;
                    break;
                }
            }
        }

        return total;
    }

    public static void main(String[] args) {
        Job[] jobs = {
            new Job(2, 100),
            new Job(1, 19),
            new Job(2, 27),
            new Job(1, 25)
        };

        System.out.println(maxProfit(jobs));
    }
}""",
        """def job_sequencing(jobs):
    jobs = sorted(jobs, key=lambda job: job[1], reverse=True)

    max_deadline = max((deadline for deadline, _ in jobs), default=0)
    slots = [False] * (max_deadline + 1)
    total_profit = 0

    for deadline, profit in jobs:
        for slot in range(min(deadline, max_deadline), 0, -1):
            if not slots[slot]:
                slots[slot] = True
                total_profit += profit
                break

    return total_profit


jobs = [(2, 100), (1, 19), (2, 27), (1, 25)]
print(job_sequencing(jobs))""",
        """#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int deadline;
    int profit;
} Job;

int compare(const void *a, const void *b) {
    const Job *x = a;
    const Job *y = b;
    return (y->profit > x->profit) -
           (y->profit < x->profit);
}

int jobSequencing(Job jobs[], int n) {
    qsort(jobs, n, sizeof(Job), compare);

    int maxDeadline = 0;
    for (int i = 0; i < n; i++) {
        if (jobs[i].deadline > maxDeadline)
            maxDeadline = jobs[i].deadline;
    }

    int *slots = calloc(maxDeadline + 1, sizeof(int));
    if (slots == NULL)
        return -1;

    int total = 0;

    for (int i = 0; i < n; i++) {
        int limit = jobs[i].deadline < maxDeadline
                    ? jobs[i].deadline : maxDeadline;

        for (int slot = limit; slot >= 1; slot--) {
            if (!slots[slot]) {
                slots[slot] = 1;
                total += jobs[i].profit;
                break;
            }
        }
    }

    free(slots);
    return total;
}

int main(void) {
    Job jobs[] = {
        {2, 100}, {1, 19}, {2, 27}, {1, 25}
    };

    printf("%d\\n", jobSequencing(jobs, 4));
    return 0;
}""",
        "O(n log n + nD), where D is the maximum deadline.",
        "O(D) for the time-slot array.",
        [
            "Sorting jobs by deadline instead of profit.",
            "Scheduling a job in the earliest available slot instead of the latest.",
            "Forgetting that each job takes one time unit in this version.",
            "Allocating an unnecessarily large slot array for huge deadlines."
        ]
    ),

    make_lesson(
        6,
        "Minimum Spanning Tree: Kruskal's Algorithm",
        "Hard",
        "A spanning tree connects all vertices of a connected, undirected "
        "graph without cycles. A minimum spanning tree (MST) has the "
        "minimum possible total edge weight. Kruskal's algorithm sorts "
        "edges by weight and adds an edge only when it connects two "
        "different components. Disjoint Set Union (DSU) helps detect cycles.",
        [
            "An MST contains V - 1 edges for a connected graph.",
            "Kruskal sorts edges by increasing weight.",
            "Use DSU to determine whether two vertices are already connected.",
            "Add an edge only if it joins different components.",
            "The algorithm takes O(E log E) time.",
            "For a disconnected graph, the result is a minimum spanning forest."
        ],
        "Sort all edges by increasing weight.\n"
        "Initialize each vertex as its own DSU component.\n"
        "For each edge (u, v, weight):\n"
        "If find(u) differs from find(v):\n"
        "Add the edge to the MST.\n"
        "Union the two components.\n"
        "Stop after V - 1 edges have been selected.",
        "For edges (0,1,10), (0,2,6), (0,3,5), "
        "(1,3,15), and (2,3,4), Kruskal selects weights "
        "4, 5, and 10, giving MST total weight 19.",
        """import java.util.*;

public class Main {
    static class Edge {
        int u, v, weight;

        Edge(int u, int v, int weight) {
            this.u = u;
            this.v = v;
            this.weight = weight;
        }
    }

    static class DSU {
        int[] parent, rank;

        DSU(int n) {
            parent = new int[n];
            rank = new int[n];
            for (int i = 0; i < n; i++)
                parent[i] = i;
        }

        int find(int x) {
            if (parent[x] != x)
                parent[x] = find(parent[x]);
            return parent[x];
        }

        boolean union(int a, int b) {
            a = find(a);
            b = find(b);

            if (a == b) return false;

            if (rank[a] < rank[b]) {
                int temp = a;
                a = b;
                b = temp;
            }

            parent[b] = a;
            if (rank[a] == rank[b])
                rank[a]++;

            return true;
        }
    }

    public static void main(String[] args) {
        int n = 4;
        Edge[] edges = {
            new Edge(0, 1, 10),
            new Edge(0, 2, 6),
            new Edge(0, 3, 5),
            new Edge(1, 3, 15),
            new Edge(2, 3, 4)
        };

        Arrays.sort(edges,
            Comparator.comparingInt(e -> e.weight));

        DSU dsu = new DSU(n);
        int total = 0, selected = 0;

        for (Edge e : edges) {
            if (dsu.union(e.u, e.v)) {
                total += e.weight;
                selected++;
            }
        }

        if (selected != n - 1)
            System.out.println("No spanning tree");
        else
            System.out.println(total);
    }
}""",
        """def kruskal(n, edges):
    parent = list(range(n))
    rank = [0] * n

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(a, b):
        a = find(a)
        b = find(b)

        if a == b:
            return False

        if rank[a] < rank[b]:
            a, b = b, a

        parent[b] = a

        if rank[a] == rank[b]:
            rank[a] += 1

        return True

    total = 0
    selected = 0

    for weight, u, v in sorted(edges):
        if union(u, v):
            total += weight
            selected += 1

    return total if selected == n - 1 else None


edges = [
    (10, 0, 1),
    (6, 0, 2),
    (5, 0, 3),
    (15, 1, 3),
    (4, 2, 3)
]

print(kruskal(4, edges))""",
        """#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int u, v, weight;
} Edge;

int parent[100];
int rankValue[100];

int compare(const void *a, const void *b) {
    const Edge *x = a;
    const Edge *y = b;
    return (x->weight > y->weight) -
           (x->weight < y->weight);
}

int find(int x) {
    if (parent[x] != x)
        parent[x] = find(parent[x]);
    return parent[x];
}

int unite(int a, int b) {
    a = find(a);
    b = find(b);

    if (a == b)
        return 0;

    if (rankValue[a] < rankValue[b]) {
        int temp = a;
        a = b;
        b = temp;
    }

    parent[b] = a;

    if (rankValue[a] == rankValue[b])
        rankValue[a]++;

    return 1;
}

int main(void) {
    int n = 4;
    Edge edges[] = {
        {0, 1, 10}, {0, 2, 6}, {0, 3, 5},
        {1, 3, 15}, {2, 3, 4}
    };
    int m = sizeof(edges) / sizeof(edges[0]);

    for (int i = 0; i < n; i++) {
        parent[i] = i;
        rankValue[i] = 0;
    }

    qsort(edges, m, sizeof(Edge), compare);

    int total = 0, selected = 0;

    for (int i = 0; i < m; i++) {
        if (unite(edges[i].u, edges[i].v)) {
            total += edges[i].weight;
            selected++;
        }
    }

    if (selected != n - 1)
        printf("No spanning tree\\n");
    else
        printf("%d\\n", total);

    return 0;
}""",
        "O(E log E) for sorting edges, plus near-constant amortized DSU operations.",
        "O(V) for DSU arrays, excluding edge storage.",
        [
            "Adding an edge that creates a cycle.",
            "Sorting edges in descending order.",
            "Forgetting path compression or union by rank.",
            "Assuming a disconnected graph has a spanning tree."
        ]
    )
]


data = {
    "topicId": "DSA_GREEDY",
    "topicSlug": "greedy",
    "topicName": "Greedy Algorithms",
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
print("GREEDY LEARNING MATERIALS GENERATED")
