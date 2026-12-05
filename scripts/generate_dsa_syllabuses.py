import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESOURCE = ROOT / "resources" / "dsa" / "topics"
PUBLIC = ROOT / "frontend" / "public" / "data" / "dsa" / "topics"

# Each topic has a deliberately ordered learning path.
TOPICS = {
    "strings": {
        "name": "Strings",
        "description": "String representation, traversal, transformation and pattern-based problem solving.",
        "subtopics": [
            ("String Fundamentals", ["Characters and strings", "Indexing", "Immutability", "String length"], ["Explain string representation", "Access and traverse characters", "Understand immutable and mutable strings"]),
            ("String Operations", ["Concatenation", "Comparison", "Substring", "Character conversion"], ["Perform common string operations", "Compare strings correctly", "Extract and transform substrings"]),
            ("Frequency and Hashing", ["Character frequency", "Frequency arrays", "Hash maps", "Anagrams"], ["Count character occurrences", "Compare character distributions", "Solve anagram problems"]),
            ("Two Pointers on Strings", ["Left and right pointers", "Palindrome checking", "In-place reversal"], ["Apply two pointers to strings", "Check palindromes", "Reverse character sequences"]),
            ("Pattern Matching", ["Naive matching", "Prefix function", "KMP overview"], ["Find patterns in text", "Explain prefix matching", "Understand KMP preprocessing"]),
            ("Advanced String Problems", ["Longest common prefix", "Longest substring without repetition", "String parsing"], ["Combine string techniques", "Solve substring problems", "Analyze time and space complexity"])
        ]
    },
    "searching": {
        "name": "Searching",
        "description": "Linear, binary and specialized search techniques for arrays and ordered data.",
        "subtopics": [
            ("Linear Search", ["Sequential traversal", "Target comparison", "Early termination"], ["Implement linear search", "Handle missing targets", "Analyze O(N) complexity"]),
            ("Binary Search Fundamentals", ["Sorted input", "Search interval", "Middle index", "Interval updates"], ["Explain binary search requirements", "Implement iterative binary search", "Avoid off-by-one errors"]),
            ("Binary Search Variants", ["First occurrence", "Last occurrence", "Lower bound", "Upper bound"], ["Find boundary positions", "Handle duplicate values", "Use half-open and closed intervals"]),
            ("Binary Search on Answers", ["Monotonic predicates", "Feasibility checks", "Minimum valid answer"], ["Identify monotonic answer spaces", "Build feasibility functions", "Search for optimal boundaries"]),
            ("Search in Special Arrays", ["Rotated sorted arrays", "Nearly sorted arrays", "Peak elements"], ["Search rotated arrays", "Recognize sorted portions", "Find peak positions"]),
            ("Search Complexity and Applications", ["Comparison count", "Overflow-safe midpoint", "Search in answer spaces"], ["Compare search approaches", "Prevent midpoint overflow", "Choose an appropriate search strategy"])
        ]
    },
    "sorting": {
        "name": "Sorting",
        "description": "Comparison and non-comparison sorting algorithms, their properties and applications.",
        "subtopics": [
            ("Sorting Fundamentals", ["Ordering", "Stability", "In-place sorting", "Time complexity"], ["Explain sorting properties", "Compare sorting algorithms", "Choose a sorting method"]),
            ("Elementary Sorting", ["Bubble sort", "Selection sort", "Insertion sort"], ["Trace elementary sorts", "Implement each algorithm", "Compare best and worst cases"]),
            ("Merge Sort", ["Divide and conquer", "Merging", "Auxiliary arrays"], ["Explain recursive splitting", "Merge sorted halves", "Analyze O(N log N) time"]),
            ("Quick Sort", ["Pivot selection", "Partitioning", "Recursive ranges"], ["Partition arrays", "Implement quick sort", "Understand worst-case behavior"]),
            ("Non-Comparison Sorting", ["Counting sort", "Radix sort", "Bucket sort"], ["Identify suitable input constraints", "Apply counting-based ordering", "Compare non-comparison methods"]),
            ("Sorting Applications", ["Custom comparators", "Interval sorting", "Inversion counting"], ["Sort records by multiple keys", "Solve interval problems", "Use sorting to simplify problems"])
        ]
    },
    "linked-lists": {
        "name": "Linked Lists",
        "description": "Dynamic node-based structures, pointer manipulation and common linked-list algorithms.",
        "subtopics": [
            ("Linked List Fundamentals", ["Nodes", "Head pointer", "Next pointer", "Dynamic allocation"], ["Explain linked-list structure", "Create and traverse nodes", "Compare arrays and linked lists"]),
            ("Singly Linked List Operations", ["Insertion", "Deletion", "Searching", "Traversal"], ["Insert at different positions", "Delete nodes safely", "Search and traverse a list"]),
            ("Doubly and Circular Lists", ["Previous pointer", "Circular links", "Bidirectional traversal"], ["Explain doubly linked lists", "Implement circular traversal", "Compare list variants"]),
            ("Reversal and Pointer Techniques", ["Iterative reversal", "Recursive reversal", "Fast and slow pointers"], ["Reverse a linked list", "Use slow and fast pointers", "Find the middle node"]),
            ("Cycle and Intersection Problems", ["Cycle detection", "Cycle entry", "List intersection"], ["Detect cycles with Floyd's algorithm", "Find cycle starting points", "Identify list intersections"]),
            ("Advanced Linked List Problems", ["Merge sorted lists", "Remove duplicates", "Kth node from end"], ["Combine sorted lists", "Remove repeated values", "Solve pointer-based interview problems"])
        ]
    },
    "stacks": {
        "name": "Stacks",
        "description": "Last-in-first-out structures and their applications in parsing and problem solving.",
        "subtopics": [
            ("Stack Fundamentals", ["LIFO principle", "Top element", "Push", "Pop", "Peek"], ["Explain stack behavior", "Perform basic operations", "Identify stack use cases"]),
            ("Stack Implementations", ["Array implementation", "Linked-list implementation", "Overflow and underflow"], ["Implement a stack using an array", "Implement a stack using nodes", "Handle boundary conditions"]),
            ("Expression Processing", ["Infix expressions", "Postfix expressions", "Prefix expressions"], ["Understand expression notation", "Convert infix to postfix", "Evaluate postfix expressions"]),
            ("Parentheses and Parsing", ["Balanced brackets", "Nested expressions", "Delimiter matching"], ["Validate bracket sequences", "Use a stack for nested structures", "Explain parsing logic"]),
            ("Monotonic Stacks", ["Next greater element", "Next smaller element", "Maintaining stack order"], ["Build monotonic stacks", "Solve next-greater problems", "Analyze linear-time stack solutions"]),
            ("Stack Applications", ["Min stack", "Histogram area", "Undo operations"], ["Design specialized stacks", "Solve histogram problems", "Recognize stack-based applications"])
        ]
    },
    "queues": {
        "name": "Queues",
        "description": "First-in-first-out structures, circular queues, deques and priority-based processing.",
        "subtopics": [
            ("Queue Fundamentals", ["FIFO principle", "Front", "Rear", "Enqueue", "Dequeue"], ["Explain queue behavior", "Perform queue operations", "Identify queue applications"]),
            ("Queue Implementations", ["Array queue", "Linked queue", "Overflow and underflow"], ["Implement queues", "Manage front and rear pointers", "Handle empty and full states"]),
            ("Circular Queue", ["Modulo indexing", "Wraparound", "Full and empty conditions"], ["Explain circular indexing", "Implement a circular queue", "Distinguish full from empty"]),
            ("Deque", ["Double-ended insertion", "Double-ended deletion", "Sliding window"], ["Use both ends of a deque", "Implement deque operations", "Apply deques to window problems"]),
            ("Priority Queue", ["Priority ordering", "Heap-backed queue", "Comparator"], ["Explain priority queues", "Insert and extract by priority", "Choose suitable ordering"]),
            ("Queue Applications", ["Breadth-first search", "Level-order traversal", "Task scheduling"], ["Use queues in BFS", "Perform level-order traversal", "Model scheduling problems"])
        ]
    },
    "recursion": {
        "name": "Recursion",
        "description": "Recursive problem decomposition, call-stack behavior, backtracking and memoization.",
        "subtopics": [
            ("Recursion Fundamentals", ["Base case", "Recursive case", "Call stack"], ["Identify base cases", "Write recursive functions", "Trace recursive calls"]),
            ("Recursion on Numbers", ["Factorial", "Power", "Digit processing"], ["Solve numeric problems recursively", "Trace return values", "Analyze recursion depth"]),
            ("Recursion on Arrays and Strings", ["Traversal", "Recursive search", "Subsequence generation"], ["Process sequences recursively", "Build recursive search solutions", "Understand overlapping calls"]),
            ("Divide and Conquer", ["Problem splitting", "Recursive subproblems", "Combining results"], ["Decompose problems", "Combine recursive results", "Form recurrence relations"]),
            ("Backtracking", ["Choose", "Explore", "Undo"], ["Build decision trees", "Implement backtracking", "Prune invalid choices"]),
            ("Recursion Optimization", ["Memoization", "Tail recursion", "Recursion depth"], ["Recognize repeated subproblems", "Add memoization", "Compare recursion and iteration"])
        ]
    },
    "hashing": {
        "name": "Hashing",
        "description": "Hash functions, hash tables and efficient lookup using sets and maps.",
        "subtopics": [
            ("Hashing Fundamentals", ["Hash functions", "Hash values", "Buckets", "Load factor"], ["Explain hashing", "Understand bucket mapping", "Describe expected lookup complexity"]),
            ("Collision Handling", ["Separate chaining", "Open addressing", "Linear probing"], ["Explain collisions", "Compare collision strategies", "Trace insertion and lookup"]),
            ("Hash Maps and Sets", ["Key-value pairs", "Unique elements", "Membership testing"], ["Use maps for frequency counting", "Use sets for uniqueness", "Choose keys appropriately"]),
            ("Frequency and Counting Problems", ["Frequency maps", "Duplicate detection", "Anagram grouping"], ["Count occurrences", "Detect duplicates", "Group values by signatures"]),
            ("Prefix Hashing Patterns", ["Prefix sums with maps", "Subarray sum", "Pair sum"], ["Combine prefix sums and hashing", "Count target-sum subarrays", "Solve pair-sum problems"]),
            ("Hashing Applications", ["Caching", "Deduplication", "Complexity and limitations"], ["Identify hashing use cases", "Discuss collision effects", "Evaluate average and worst cases"])
        ]
    },
    "trees": {
        "name": "Trees",
        "description": "Tree terminology, binary trees, traversals and common structural algorithms.",
        "subtopics": [
            ("Tree Fundamentals", ["Root", "Parent", "Child", "Leaf", "Height", "Depth"], ["Explain tree terminology", "Identify nodes and edges", "Calculate height and depth"]),
            ("Binary Tree Representation", ["Node structure", "Array representation", "Pointer representation"], ["Represent binary trees", "Build binary tree nodes", "Compare representations"]),
            ("Tree Traversals", ["Preorder", "Inorder", "Postorder", "Level order"], ["Perform depth-first traversals", "Perform breadth-first traversal", "Determine traversal output"]),
            ("Binary Tree Properties", ["Height", "Size", "Leaf count", "Balanced tree"], ["Calculate tree properties", "Check structural conditions", "Analyze recursive solutions"]),
            ("Tree Construction", ["Build from traversals", "Recursive construction", "Subtree boundaries"], ["Reconstruct trees from traversal data", "Identify subtree ranges", "Trace construction"]),
            ("Advanced Tree Problems", ["Diameter", "Lowest common ancestor", "Path sums"], ["Compute tree diameter", "Find common ancestors", "Solve root-to-leaf path problems"])
        ]
    },
    "bst": {
        "name": "Binary Search Trees",
        "description": "Ordered binary trees supporting search, insertion, deletion and range queries.",
        "subtopics": [
            ("BST Fundamentals", ["Ordering property", "Left subtree", "Right subtree"], ["Explain the BST invariant", "Identify valid BSTs", "Relate inorder traversal to sorted order"]),
            ("BST Searching", ["Target comparison", "Iterative search", "Recursive search"], ["Search for keys", "Trace search paths", "Analyze tree-height complexity"]),
            ("BST Insertion", ["Finding insertion position", "Leaf insertion", "Duplicate-key policy"], ["Insert keys correctly", "Preserve the BST property", "Handle duplicate values"]),
            ("BST Deletion", ["Leaf deletion", "One-child deletion", "Two-child deletion"], ["Delete nodes in all cases", "Use inorder successor or predecessor", "Preserve ordering"]),
            ("BST Queries", ["Minimum", "Maximum", "Predecessor", "Successor", "Range search"], ["Find minimum and maximum", "Find predecessor and successor", "Perform range queries"]),
            ("Balanced BST Concepts", ["Skewed trees", "AVL overview", "Red-black tree overview"], ["Explain degeneration", "Understand balancing motivation", "Compare balanced-tree guarantees"])
        ]
    },
    "heaps": {
        "name": "Heaps",
        "description": "Complete binary trees with heap ordering, priority queues and top-k algorithms.",
        "subtopics": [
            ("Heap Fundamentals", ["Complete binary tree", "Min heap", "Max heap", "Heap property"], ["Explain heap structure", "Distinguish min and max heaps", "Map nodes to array indices"]),
            ("Heap Operations", ["Insert", "Extract root", "Sift up", "Sift down"], ["Insert values", "Remove the root", "Restore heap order"]),
            ("Heap Construction", ["Heapify", "Bottom-up build", "Build complexity"], ["Build a heap from an array", "Trace heapify", "Explain O(N) construction"]),
            ("Heap Sort", ["Repeated extraction", "In-place sorting", "Heap order"], ["Perform heap sort", "Trace extraction steps", "Analyze complexity"]),
            ("Priority Queue Applications", ["Task priorities", "K largest elements", "K smallest elements"], ["Use priority queues", "Solve top-k problems", "Select min or max heap appropriately"]),
            ("Advanced Heap Problems", ["Merge sorted sequences", "Running median", "Two heaps"], ["Merge sorted data", "Maintain a running median", "Combine heaps for efficient queries"])
        ]
    },
    "graphs": {
        "name": "Graphs",
        "description": "Graph representations, traversal, connectivity, shortest paths and spanning trees.",
        "subtopics": [
            ("Graph Fundamentals", ["Vertices", "Edges", "Directed graphs", "Undirected graphs", "Weighted graphs"], ["Explain graph terminology", "Classify graph types", "Identify common graph properties"]),
            ("Graph Representations", ["Adjacency matrix", "Adjacency list", "Edge list"], ["Represent graphs", "Compare space requirements", "Choose a representation"]),
            ("Breadth-First Search", ["Queue", "Visited array", "Levels", "Shortest path in unweighted graphs"], ["Implement BFS", "Track visited vertices", "Find unweighted shortest paths"]),
            ("Depth-First Search", ["Recursion", "Explicit stack", "Connected components"], ["Implement DFS", "Explore connected components", "Avoid revisiting vertices"]),
            ("Cycle Detection and Topological Sort", ["Directed cycles", "Undirected cycles", "Indegree", "Kahn's algorithm"], ["Detect cycles", "Topologically order a DAG", "Recognize when topological sorting applies"]),
            ("Shortest Paths and Spanning Trees", ["Dijkstra", "Bellman-Ford overview", "Kruskal", "Prim"], ["Choose a shortest-path algorithm", "Understand negative-edge limitations", "Explain minimum spanning trees"])
        ]
    },
    "greedy": {
        "name": "Greedy Algorithms",
        "description": "Locally optimal choices, correctness reasoning and classic optimization problems.",
        "subtopics": [
            ("Greedy Fundamentals", ["Local optimum", "Global optimum", "Greedy choice"], ["Explain greedy decision-making", "Identify candidate choices", "Recognize when greedy may fail"]),
            ("Greedy Correctness", ["Exchange argument", "Stays-ahead argument", "Optimal substructure"], ["Justify greedy choices", "Compare greedy and dynamic programming", "Construct counterexamples"]),
            ("Interval Problems", ["Activity selection", "Interval scheduling", "Meeting rooms"], ["Sort intervals strategically", "Select non-overlapping activities", "Reason about interval boundaries"]),
            ("Fractional and Knapsack Patterns", ["Value-to-weight ratio", "Fractional knapsack", "Limitations for 0/1 knapsack"], ["Apply ratio-based selection", "Solve fractional knapsack", "Explain why 0/1 knapsack needs other methods"]),
            ("Greedy on Graphs", ["Minimum spanning tree", "Kruskal", "Prim"], ["Apply greedy edge selection", "Use disjoint sets conceptually", "Compare MST algorithms"]),
            ("Greedy Applications", ["Huffman coding", "Job sequencing", "Minimum platforms"], ["Build greedy schedules", "Understand Huffman merging", "Analyze greedy complexity"])
        ]
    },
    "dynamic-programming": {
        "name": "Dynamic Programming",
        "description": "Overlapping subproblems, state design, transitions, memoization and tabulation.",
        "subtopics": [
            ("DP Fundamentals", ["Overlapping subproblems", "Optimal substructure", "State", "Transition"], ["Recognize DP patterns", "Define states", "Write recurrence relations"]),
            ("Memoization", ["Top-down approach", "Cache", "Base states"], ["Convert recursion to memoization", "Choose cache dimensions", "Avoid repeated computation"]),
            ("Tabulation", ["Bottom-up approach", "Iteration order", "Space optimization"], ["Build DP tables", "Choose evaluation order", "Optimize memory when possible"]),
            ("One-Dimensional DP", ["Fibonacci", "Climbing stairs", "House robber"], ["Define one-dimensional states", "Derive transitions", "Trace table values"]),
            ("Grid and Two-Dimensional DP", ["Grid paths", "Minimum path sum", "String DP"], ["Define two-dimensional states", "Handle boundaries", "Solve grid and sequence problems"]),
            ("Knapsack and Subsequence DP", ["0/1 knapsack", "Subset sum", "Longest common subsequence", "Longest increasing subsequence"], ["Model capacity-based choices", "Solve subset-sum problems", "Recognize subsequence DP patterns"])
        ]
    }
}

def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

def main():
    RESOURCE.mkdir(parents=True, exist_ok=True)
    PUBLIC.mkdir(parents=True, exist_ok=True)

    course = json.loads((ROOT / "resources/dsa/course.json").read_text(encoding="utf-8"))
    sequence_by_slug = {slug: i + 1 for i, slug in enumerate(course["topics"])}

    created = 0
    for slug, config in TOPICS.items():
        code = slug.upper().replace("-", "_")
        subtopics = []

        for index, (title, concepts, objectives) in enumerate(config["subtopics"], start=1):
            subtopics.append({
                "subtopicId": f"{code}_{index:02d}",
                "title": title,
                "sequence": index,
                "concepts": concepts,
                "learningObjectives": objectives
            })

        data = {
            "topicId": f"DSA_{code}",
            "courseId": "DSA",
            "topicName": config["name"],
            "topicSlug": slug,
            "sequence": sequence_by_slug[slug],
            "description": config["description"],
            "difficultyLevels": ["Easy", "Medium", "Hard"],
            "subtopics": subtopics,
            "completionCriteria": [
                "Complete the topic lessons.",
                "Attempt questions across all difficulty levels.",
                "Review coding solutions and analyze complexity."
            ]
        }

        write_json(RESOURCE / f"{slug}.json", data)
        write_json(PUBLIC / f"{slug}.json", data)
        created += 1
        print(f"Created syllabus: {slug} ({len(subtopics)} subtopics)")

    print(f"\nSUCCESS: Created {created} topic syllabuses.")
    print("Existing Arrays syllabus was not modified.")

if __name__ == "__main__":
    main()
