
import json
from pathlib import Path

TOPICS = {
    "strings": ("Strings", [
        ("STR_001", "Coding", "Easy", "Reverse a String", "Given a string, print it in reverse order.", "Input a string. Output the reversed string.", "hello", "olleh", "Use two pointers or reverse traversal."),
        ("STR_002", "Coding", "Easy", "Check Palindrome", "Check whether a string reads the same forward and backward.", "Input a string. Output YES or NO.", "madam", "YES", "Compare characters from both ends."),
        ("STR_003", "Coding", "Medium", "First Non-Repeating Character", "Find the first character that appears exactly once.", "Input a string. Output the first non-repeating character, or -1.", "swiss", "w", "Count frequencies, then scan the string."),
        ("STR_004", "Coding", "Medium", "Longest Substring Without Repeating Characters", "Find the length of the longest substring containing no repeated characters.", "Input a string. Output the maximum length.", "abcabcbb", "3", "Use a sliding window and last-seen positions."),
        ("STR_005", "MCQ", "Easy", "String Immutability", "Which statement about Java String objects is correct?", "Choose the correct option.", "A) Strings are mutable | B) Strings are immutable | C) Strings are always numeric | D) Strings cannot be compared", "B", "Java String objects are immutable."),
        ("STR_006", "MCQ", "Medium", "StringBuilder", "Which Java class is suitable for repeatedly modifying a string?", "Choose the correct option.", "A) String | B) StringBuilder | C) Integer | D) Character", "B", "StringBuilder supports mutable character sequences."),
        ("STR_007", "Theory and Interview", "Easy", "Substring vs Subsequence", "Explain the difference between a substring and a subsequence.", "Write a short explanation with one example.", "For ABCD, give one substring and one subsequence.", "Substring: BC; subsequence: BD", "A substring is contiguous; a subsequence preserves order but may skip characters."),
        ("STR_008", "Theory and Interview", "Medium", "Anagram Detection", "Explain how you would determine whether two strings are anagrams.", "Describe an efficient approach.", "listen and silent", "Both contain the same character frequencies.", "Use frequency counting or sorting."),
        ("STR_009", "Output Based", "Easy", "Character Access", "What is printed by the following Python expression?", "Output the result.", "s = 'PYTHON'; print(s[2])", "T", "String indexing starts at zero."),
        ("STR_010", "Output Based", "Medium", "String Slicing", "What is printed by this Python code?", "Output the result.", "s = 'PROGRAM'; print(s[1:4])", "ROG", "The starting index is included and the ending index is excluded.")
    ]),
    "searching": ("Searching", [
        ("SEA_001", "Coding", "Easy", "Linear Search", "Find the index of a target in an array, or -1 if absent.", "Input n, n integers, and target. Output its first index.", "5 | 4 8 2 9 6 | 9", "3", "Scan elements from left to right."),
        ("SEA_002", "Coding", "Easy", "Binary Search", "Find a target in a sorted array using binary search.", "Input n, sorted elements, and target. Output its index or -1.", "5 | 1 3 5 7 9 | 7", "3", "Repeatedly halve the search interval."),
        ("SEA_003", "Coding", "Medium", "First Occurrence", "Find the first occurrence of a target in a sorted array with duplicates.", "Input n, sorted elements, and target. Output the first index or -1.", "6 | 1 2 2 2 4 5 | 2", "1", "On a match, continue searching to the left."),
        ("SEA_004", "Coding", "Hard", "Search in Rotated Sorted Array", "Search for a target in a rotated sorted array with distinct values.", "Input n, array, and target. Output its index or -1.", "7 | 4 5 6 7 0 1 2 | 0", "4", "Identify the sorted half at every step."),
        ("SEA_005", "MCQ", "Easy", "Linear Search Complexity", "What is the worst-case time complexity of linear search?", "Choose the correct option.", "A) O(1) | B) O(log n) | C) O(n) | D) O(n log n)", "C", "In the worst case every element is inspected."),
        ("SEA_006", "MCQ", "Medium", "Binary Search Requirement", "What is the standard prerequisite for binary search on an array?", "Choose the correct option.", "A) Array must be sorted | B) Array must contain positive values | C) Array must have even length | D) No prerequisite", "A", "Binary search relies on sorted order."),
        ("SEA_007", "Theory and Interview", "Easy", "Linear vs Binary Search", "Compare linear search and binary search.", "Mention their time complexities and a key requirement.", "Compare on a sorted array.", "Linear: O(n); binary: O(log n), requires sorted data.", "Explain the difference in how the search interval changes."),
        ("SEA_008", "Theory and Interview", "Medium", "Binary Search Boundaries", "Why are off-by-one errors common in binary search?", "Explain how inclusive boundaries should be maintained.", "Consider low = 0 and high = n - 1.", "Incorrect boundary updates can skip candidates or cause infinite loops.", "State the loop invariant and update rules."),
        ("SEA_009", "Output Based", "Easy", "Search Result", "What does this Python code print?", "Output the result.", "a = [2, 4, 6, 8]; print(a.index(6))", "2", "The index method returns a zero-based position."),
        ("SEA_010", "Output Based", "Medium", "Binary Search Midpoint", "What is the midpoint when low = 2 and high = 8 using integer division?", "Output the midpoint.", "mid = (2 + 8) // 2", "5", "Integer division discards the fractional part.")
    ]),
    "sorting": ("Sorting", [
        ("SOR_001", "Coding", "Easy", "Sort an Array", "Sort an array in ascending order.", "Input n and n integers. Output the sorted array.", "5 | 4 1 3 2 5", "1 2 3 4 5", "Use a standard sorting algorithm or library."),
        ("SOR_002", "Coding", "Easy", "Bubble Sort", "Sort an array using bubble sort.", "Input n and n integers. Output the sorted array.", "4 | 5 1 4 2", "1 2 4 5", "Swap adjacent out-of-order elements."),
        ("SOR_003", "Coding", "Medium", "Merge Two Sorted Arrays", "Merge two sorted arrays into one sorted array.", "Input lengths and both arrays. Output the merged array.", "3 3 | 1 4 7 | 2 3 8", "1 2 3 4 7 8", "Use two pointers."),
        ("SOR_004", "Coding", "Hard", "Inversion Count", "Count pairs i and j where i is less than j and a[i] is greater than a[j].", "Input n and array. Output inversion count.", "4 | 8 4 2 1", "6", "Use a modified merge sort for O(n log n)."),
        ("SOR_005", "MCQ", "Easy", "Bubble Sort", "What is the worst-case time complexity of bubble sort?", "Choose the correct option.", "A) O(n) | B) O(log n) | C) O(n^2) | D) O(n log n)", "C", "Nested passes compare adjacent elements."),
        ("SOR_006", "MCQ", "Medium", "Merge Sort Stability", "Which statement about standard merge sort is correct?", "Choose the correct option.", "A) It is stable when ties are merged consistently | B) It is always O(n^2) | C) It requires sorted input | D) It uses no extra space in the usual array implementation", "A", "A stable merge preserves the relative order of equal elements."),
        ("SOR_007", "Theory and Interview", "Easy", "Stable Sorting", "What does stability mean in a sorting algorithm?", "Explain with a small example.", "Two records have the same key.", "Their original relative order is preserved.", "Distinguish stability from in-place sorting."),
        ("SOR_008", "Theory and Interview", "Medium", "Quick Sort vs Merge Sort", "Compare quick sort and merge sort.", "Discuss average time, worst-case time, and extra space.", "Consider array-based implementations.", "Quick sort average O(n log n), worst O(n^2); merge sort O(n log n), usually O(n) extra array space.", "Mention pivot choice and merging."),
        ("SOR_009", "Output Based", "Easy", "Sorted Result", "What is printed after sorting this Python list?", "Output the result.", "a = [3, 1, 2]; a.sort(); print(a)", "[1, 2, 3]", "The sort method changes the list in place."),
        ("SOR_010", "Output Based", "Medium", "Selection Sort Pass", "What is the array after the first pass of selection sort?", "Output the array after selecting the minimum element.", "[5, 3, 4, 1]", "[1, 3, 4, 5]", "The smallest remaining element is swapped into the first position.")
    ]),
    "linked-lists": ("Linked Lists", [
        ("LL_001", "Coding", "Easy", "Create and Display a Linked List", "Create a singly linked list from n values and display it.", "Input n and n values. Output the list in order.", "3 | 10 20 30", "10 20 30", "Create nodes and connect their next pointers."),
        ("LL_002", "Coding", "Easy", "Count Nodes", "Count the nodes in a singly linked list.", "Input n and n values. Output the node count.", "4 | 2 4 6 8", "4", "Traverse until the pointer becomes null."),
        ("LL_003", "Coding", "Medium", "Reverse a Linked List", "Reverse a singly linked list iteratively.", "Input n and n values. Output the reversed list.", "4 | 1 2 3 4", "4 3 2 1", "Maintain previous, current, and next pointers."),
        ("LL_004", "Coding", "Hard", "Detect a Cycle", "Determine whether a singly linked list contains a cycle.", "For a supplied linked-list structure, output YES or NO.", "1 -> 2 -> 3 -> 2", "YES", "Use Floyd's slow and fast pointer algorithm."),
        ("LL_005", "MCQ", "Easy", "Linked List Node", "What does a node in a singly linked list usually contain?", "Choose the correct option.", "A) Data and next pointer | B) Only an index | C) Only a previous pointer | D) A fixed array", "A", "A singly linked node stores data and a reference to the next node."),
        ("LL_006", "MCQ", "Medium", "Middle Node", "Which technique finds the middle node in one traversal?", "Choose the correct option.", "A) Two nested loops | B) Slow and fast pointers | C) Sorting | D) Binary search", "B", "The fast pointer moves twice as quickly as the slow pointer."),
        ("LL_007", "Theory and Interview", "Easy", "Array vs Linked List", "Compare arrays and linked lists.", "Mention memory layout and access time.", "Compare random access.", "Arrays provide O(1) indexed access; linked lists require O(n) traversal.", "Also mention insertion and memory overhead."),
        ("LL_008", "Theory and Interview", "Medium", "Floyd Cycle Detection", "Explain why slow and fast pointers detect a cycle.", "Describe how the two pointers move.", "Slow moves one step and fast moves two.", "Inside a cycle, the faster pointer eventually meets the slower pointer.", "Explain the meeting condition and O(1) extra space."),
        ("LL_009", "Output Based", "Easy", "List Traversal", "What values are printed by this traversal?", "Output the result.", "head = [5, 10, 15]; print(head[1])", "10", "The second element has index one in this illustrative list."),
        ("LL_010", "Output Based", "Medium", "Pointer Update", "After reversing one link, what does current.next = previous achieve?", "Give a short answer.", "previous = NULL; current = firstNode; current.next = previous", "The first node now points to NULL.", "This is the pointer reversal step.")
    ]),
    "stacks": ("Stacks", [
        ("STK_001", "Coding", "Easy", "Implement Stack", "Implement push and pop operations using an array.", "Process a sequence of stack operations and print popped values.", "PUSH 5 | PUSH 8 | POP", "8", "Use a top index."),
        ("STK_002", "Coding", "Easy", "Reverse a String Using Stack", "Reverse a string using a stack.", "Input a string. Output its reverse.", "hello", "olleh", "Push characters and pop them."),
        ("STK_003", "Coding", "Medium", "Balanced Parentheses", "Check whether brackets are balanced and correctly nested.", "Input an expression. Output YES or NO.", "{[()]}", "YES", "Push opening brackets and match closing brackets."),
        ("STK_004", "Coding", "Hard", "Next Greater Element", "For every array element, find the first greater element to its right, or -1.", "Input n and array. Output answers.", "4 | 4 5 2 10", "5 10 10 -1", "Use a monotonic decreasing stack."),
        ("STK_005", "MCQ", "Easy", "Stack Principle", "Which principle does a stack follow?", "Choose the correct option.", "A) FIFO | B) LIFO | C) Random order | D) Sorted order", "B", "The last inserted element is removed first."),
        ("STK_006", "MCQ", "Medium", "Stack Applications", "Which is a common application of a stack?", "Choose the correct option.", "A) Function call management | B) Direct random access | C) Sorting every array automatically | D) Database indexing only", "A", "Function calls use a call stack."),
        ("STK_007", "Theory and Interview", "Easy", "Stack Operations", "Explain push, pop, and peek.", "Describe what each operation does.", "Consider a stack of integers.", "Push inserts, pop removes the top, and peek reads the top without removing it.", "Mention underflow and overflow."),
        ("STK_008", "Theory and Interview", "Medium", "Infix and Postfix", "Explain the difference between infix and postfix expressions.", "Give one equivalent example.", "A + B", "Infix: A + B; postfix: AB+", "Postfix places operators after operands."),
        ("STK_009", "Output Based", "Easy", "Stack Push and Pop", "What is printed by this Python code?", "Output the result.", "s = []; s.append(3); s.append(7); print(s.pop())", "7", "Pop removes the most recently pushed element."),
        ("STK_010", "Output Based", "Medium", "Stack Top", "What is the top element after these operations?", "Output the top value.", "Push 2, push 4, pop, push 6", "6", "Track the last inserted element after each operation.")
    ]),
    "queues": ("Queues", [
        ("QUE_001", "Coding", "Easy", "Implement a Queue", "Implement enqueue and dequeue operations using an array.", "Process queue operations and print dequeued values.", "ENQUEUE 4 | ENQUEUE 7 | DEQUEUE", "4", "Maintain front and rear positions."),
        ("QUE_002", "Coding", "Easy", "Reverse a Queue", "Reverse a queue using a stack.", "Input n and queue elements. Output the reversed queue.", "4 | 1 2 3 4", "4 3 2 1", "Move elements to a stack, then back."),
        ("QUE_003", "Coding", "Medium", "Circular Queue", "Implement a circular queue with a fixed capacity.", "Process insert and delete operations.", "Capacity 3; insert 1, 2; delete; insert 3", "Front-to-rear: 2 3", "Update indices using modulo capacity."),
        ("QUE_004", "Coding", "Hard", "First Non-Repeating Character in a Stream", "After each incoming character, report the first non-repeating character or -1.", "Input a lowercase character stream. Output one answer per character.", "aabc", "a -1 b b", "Use a frequency array and a queue of candidate characters."),
        ("QUE_005", "MCQ", "Easy", "Queue Principle", "Which principle does a standard queue follow?", "Choose the correct option.", "A) LIFO | B) FIFO | C) Highest priority first | D) Random order", "B", "The first inserted element is removed first."),
        ("QUE_006", "MCQ", "Medium", "Circular Queue", "Why is a circular queue useful?", "Choose the correct option.", "A) Reuses freed array positions | B) Sorts data | C) Removes the front pointer | D) Allows binary search", "A", "Modulo indexing allows the rear to wrap around."),
        ("QUE_007", "Theory and Interview", "Easy", "Queue Applications", "Describe two real-world applications of queues.", "Give two examples and explain FIFO behavior.", "Consider a printer queue.", "Printer jobs and service lines process requests in arrival order.", "Relate the examples to FIFO."),
        ("QUE_008", "Theory and Interview", "Medium", "Queue vs Deque", "What is the difference between a queue and a deque?", "Explain the allowed insertion and deletion ends.", "Compare their operations.", "A queue typically inserts at rear and deletes at front; a deque supports both ends.", "Mention restricted-input or restricted-output variants."),
        ("QUE_009", "Output Based", "Easy", "Queue Removal", "What is printed by this Python code?", "Output the result.", "from collections import deque; q = deque([2, 4, 6]); print(q.popleft())", "2", "popleft removes the front element."),
        ("QUE_010", "Output Based", "Medium", "Circular Index", "What is (rear + 1) modulo 5 when rear is 4?", "Output the index.", "(4 + 1) % 5", "0", "The index wraps back to the beginning.")
    ]),
    "recursion": ("Recursion", [
        ("REC_001", "Coding", "Easy", "Factorial Using Recursion", "Calculate n factorial using recursion.", "Input n. Output n factorial.", "5", "120", "Use factorial(n) = n * factorial(n-1), with factorial(0) = 1."),
        ("REC_002", "Coding", "Easy", "Sum of Natural Numbers", "Find the sum from 1 to n using recursion.", "Input n. Output the sum.", "5", "15", "Use n + sum(n-1), with sum(0) = 0."),
        ("REC_003", "Coding", "Medium", "Recursive Binary Search", "Search a target in a sorted array using recursive binary search.", "Input n, sorted values, and target. Output index or -1.", "5 | 1 3 5 7 9 | 7", "3", "Pass updated low and high boundaries to recursive calls."),
        ("REC_004", "Coding", "Hard", "Generate Subsets", "Generate all subsets of a set of distinct integers.", "Input n and values. Output all subsets.", "2 | 1 2", "[], [1], [2], [1,2]", "Use include/exclude backtracking."),
        ("REC_005", "MCQ", "Easy", "Base Case", "What is the purpose of a base case in recursion?", "Choose the correct option.", "A) Stop recursion | B) Increase memory | C) Sort input | D) Repeat forever", "A", "A base case terminates recursive calls."),
        ("REC_006", "MCQ", "Medium", "Call Stack", "Where are active recursive function calls generally stored?", "Choose the correct option.", "A) Call stack | B) Queue only | C) Heap sort array | D) Database", "A", "Each call has its own stack frame."),
        ("REC_007", "Theory and Interview", "Easy", "Recursion", "What is recursion? Explain with a simple example.", "Define recursion and identify its two essential parts.", "Use factorial as an example.", "A function calls itself; it needs a base case and a recursive case.", "Explain how input size decreases."),
        ("REC_008", "Theory and Interview", "Medium", "Recursion vs Iteration", "Compare recursion and iteration.", "Discuss termination, memory, and readability.", "Use factorial as an example.", "Recursion uses function calls and stack space; iteration uses loops and often constant auxiliary space.", "Mention possible stack overflow."),
        ("REC_009", "Output Based", "Easy", "Recursive Countdown", "What is printed by this Python function?", "Output the sequence.", "def f(n):\n if n == 0: return\n print(n, end=' ')\n f(n-1)\nf(3)", "3 2 1", "The print occurs before the recursive call."),
        ("REC_010", "Output Based", "Medium", "Recursive Return", "What does this function return for f(4)?", "Output the value.", "def f(n):\n if n == 0: return 0\n return n + f(n-1)\nprint(f(4))", "10", "The recursive calls add 4 + 3 + 2 + 1.")
    ]),
    "hashing": ("Hashing", [
        ("HAS_001", "Coding", "Easy", "Frequency of Elements", "Count the frequency of each integer in an array.", "Input n and values. Output each distinct value and its count.", "5 | 1 2 1 3 2", "1:2 2:2 3:1", "Use a hash map or frequency array."),
        ("HAS_002", "Coding", "Easy", "Find Duplicate", "Determine whether an array contains any duplicate value.", "Input n and values. Output YES or NO.", "4 | 1 2 3 2", "YES", "Track values already seen in a set."),
        ("HAS_003", "Coding", "Medium", "Two Sum", "Find two distinct indices whose values sum to a target.", "Input n, values, and target. Output a valid pair of indices or -1.", "4 | 2 7 11 15 | 9", "0 1", "Store previously seen values and their indices."),
        ("HAS_004", "Coding", "Hard", "Longest Consecutive Sequence", "Find the length of the longest consecutive integer sequence in an unsorted array.", "Input n and values. Output the maximum length.", "6 | 100 4 200 1 3 2", "4", "Use a set and begin counting only at sequence starts."),
        ("HAS_005", "MCQ", "Easy", "Hash Table", "What is the average-case lookup time of a well-designed hash table?", "Choose the correct option.", "A) O(1) | B) O(n) | C) O(n log n) | D) O(n^2)", "A", "Average-case lookup is constant time under suitable assumptions."),
        ("HAS_006", "MCQ", "Medium", "Collision", "What is a hash collision?", "Choose the correct option.", "A) Two keys map to the same slot | B) A table becomes sorted | C) A key is deleted | D) A loop ends", "A", "Different keys can produce the same hash index."),
        ("HAS_007", "Theory and Interview", "Easy", "Hashing", "What is hashing and why is it useful?", "Explain hash functions and hash tables.", "Consider checking whether an item was seen before.", "Hashing maps keys to table positions and supports efficient lookup.", "Mention average-case performance."),
        ("HAS_008", "Theory and Interview", "Medium", "Collision Resolution", "Compare chaining and open addressing.", "Explain how each handles collisions.", "Use a hash table with two colliding keys.", "Chaining stores multiple entries per bucket; open addressing probes other slots.", "Mention load factor and clustering."),
        ("HAS_009", "Output Based", "Easy", "Set Size", "What is printed by this Python code?", "Output the result.", "s = {1, 2, 2, 3}; print(len(s))", "3", "A set stores unique values."),
        ("HAS_010", "Output Based", "Medium", "Dictionary Update", "What is printed after this dictionary update?", "Output the result.", "d = {'a': 2}; d['a'] += 3; print(d['a'])", "5", "The existing value is incremented.")
    ]),
    "trees": ("Trees", [
        ("TRE_001", "Coding", "Easy", "Inorder Traversal", "Print the inorder traversal of a binary tree.", "Input a binary tree in the format specified by your implementation. Output inorder values.", "Root 2; left 1; right 3", "1 2 3", "Visit left subtree, node, then right subtree."),
        ("TRE_002", "Coding", "Easy", "Count Tree Nodes", "Count all nodes in a binary tree.", "Input a tree. Output its node count.", "Root 1 with children 2 and 3", "3", "Count one for the current node plus both subtrees."),
        ("TRE_003", "Coding", "Medium", "Level Order Traversal", "Print a binary tree level by level.", "Input a tree. Output nodes in level order.", "Root 1; children 2 and 3", "1 2 3", "Use a queue."),
        ("TRE_004", "Coding", "Hard", "Diameter of Binary Tree", "Find the diameter, measured in number of edges, of a binary tree.", "Input a tree. Output its diameter.", "Root 1; children 2 and 3; node 2 has child 4", "3", "Compute subtree heights and update the best left-height plus right-height."),
        ("TRE_005", "MCQ", "Easy", "Leaf Node", "What is a leaf node?", "Choose the correct option.", "A) Node with no children | B) Root only | C) Node with two parents | D) Node with one child only", "A", "A leaf has no children."),
        ("TRE_006", "MCQ", "Medium", "Tree Traversal", "Which traversal visits the root between the left and right subtrees?", "Choose the correct option.", "A) Inorder | B) Preorder | C) Postorder | D) Level order", "A", "Inorder follows left, root, right."),
        ("TRE_007", "Theory and Interview", "Easy", "Tree Terminology", "Define root, leaf, parent, child, and height.", "Give a concise definition of each term.", "Use a small binary tree.", "Root has no parent; leaf has no children; parent-child describes an edge; height is the longest downward path.", "State whether height is measured in edges or nodes."),
        ("TRE_008", "Theory and Interview", "Medium", "BFS vs DFS", "Compare breadth-first search and depth-first search on trees.", "Discuss traversal order and typical data structures.", "Consider a binary tree.", "BFS uses a queue and visits levels; DFS explores paths using recursion or a stack.", "Give time complexity O(n) for both."),
        ("TRE_009", "Output Based", "Easy", "Inorder Sequence", "What is the inorder traversal of this tree?", "Output the sequence.", "Root 2; left child 1; right child 3", "1 2 3", "Visit left, root, right."),
        ("TRE_010", "Output Based", "Medium", "Leaf Count", "How many leaves are in a full binary tree with 7 nodes?", "Output the number of leaves.", "A perfect binary tree with 7 nodes", "4", "The bottom level contains four leaves.")
    ]),
    "bst": ("Binary Search Trees", [
        ("BST_001", "Coding", "Easy", "Search in a BST", "Search for a key in a binary search tree.", "Given a BST and key, output FOUND or NOT FOUND.", "BST values 8, 3, 10, 1, 6; key 6", "FOUND", "Compare the key and choose left or right."),
        ("BST_002", "Coding", "Easy", "Find Minimum in BST", "Find the minimum value in a non-empty BST.", "Input BST values. Output the minimum.", "8 3 10 1 6", "1", "Follow left child pointers."),
        ("BST_003", "Coding", "Medium", "Insert into BST", "Insert a distinct key into a binary search tree.", "Input existing values and key. Output inorder traversal.", "5 | 8 3 10 1 6 | 4", "1 3 4 6 8 10", "Follow BST ordering to find the insertion position."),
        ("BST_004", "Coding", "Hard", "Validate BST", "Determine whether a binary tree satisfies strict BST ordering.", "Input a binary tree. Output YES or NO.", "Root 5; left 3; right 8; node 3 right child 6", "NO", "Carry valid lower and upper bounds through recursion."),
        ("BST_005", "MCQ", "Easy", "BST Property", "Which ordering property defines a strict BST?", "Choose the correct option.", "A) Left values smaller and right values larger | B) Every node has two children | C) All values are equal | D) Root is always minimum", "A", "Every node's entire left subtree is smaller and right subtree larger."),
        ("BST_006", "MCQ", "Medium", "BST Inorder", "What does inorder traversal of a BST with distinct keys produce?", "Choose the correct option.", "A) Ascending order | B) Descending order always | C) Random order | D) Level order", "A", "Inorder traversal visits left, root, right."),
        ("BST_007", "Theory and Interview", "Easy", "BST vs Binary Tree", "Differentiate a binary tree from a binary search tree.", "Explain the ordering constraint.", "Consider a node with left and right children.", "A binary tree has at most two children per node; a BST also maintains key ordering.", "Not every binary tree is a BST."),
        ("BST_008", "Theory and Interview", "Medium", "BST Complexity", "Explain why BST operations can be O(log n) or O(n).", "Discuss balanced and skewed trees.", "Compare a balanced tree with a chain-shaped tree.", "Balanced height gives O(log n); a skewed tree can have height O(n).", "Mention self-balancing BSTs."),
        ("BST_009", "Output Based", "Easy", "BST Inorder", "What is printed by inorder traversal?", "Output the result.", "Root 4; left 2; right 6", "2 4 6", "Inorder returns sorted keys for a BST."),
        ("BST_010", "Output Based", "Medium", "BST Search Direction", "At a BST node with value 10, where should key 7 be searched?", "Choose left or right.", "Current node = 10; key = 7", "LEFT", "A smaller key is searched in the left subtree.")
    ]),
    "heaps": ("Heaps", [
        ("HEA_001", "Coding", "Easy", "Find Maximum Using Max Heap", "Build a max heap and output its maximum element.", "Input n and values. Output the maximum.", "5 | 3 9 2 7 4", "9", "The maximum is stored at the root."),
        ("HEA_002", "Coding", "Easy", "Heap Insertion", "Insert a value into a max heap while maintaining heap order.", "Input a heap and value. Output the resulting heap.", "Heap: 50 30 40 10 20; insert 45", "50 30 45 10 20 40", "Append and sift up."),
        ("HEA_003", "Coding", "Medium", "Kth Largest Element", "Find the kth largest element in an array.", "Input n, values, and k. Output the kth largest value.", "5 | 3 2 1 5 4 | 2", "4", "Use a min heap of size k or a max heap."),
        ("HEA_004", "Coding", "Hard", "Merge K Sorted Arrays", "Merge k sorted arrays into one sorted array.", "Input k sorted arrays. Output the merged sequence.", "[1,4], [1,3], [2,6]", "1 1 2 3 4 6", "Use a min heap containing the current smallest candidate from each array."),
        ("HEA_005", "MCQ", "Easy", "Max Heap", "What is the defining property of a max heap?", "Choose the correct option.", "A) Parent is at least as large as its children | B) Parent is always smallest | C) All elements are sorted | D) Every node has two children", "A", "The maximum element is at the root."),
        ("HEA_006", "MCQ", "Medium", "Heap Construction", "What is the time complexity of building a binary heap using bottom-up heapify?", "Choose the correct option.", "A) O(n) | B) O(log n) | C) O(n log n) | D) O(n^2)", "A", "The aggregate work of bottom-up heap construction is linear."),
        ("HEA_007", "Theory and Interview", "Easy", "Heap Structure", "Explain the complete binary tree property of a binary heap.", "Describe how levels are filled.", "Consider a heap stored in an array.", "All levels except possibly the last are full; the last is filled from left to right.", "Connect this property to array representation."),
        ("HEA_008", "Theory and Interview", "Medium", "Heap vs BST", "Compare a binary heap and a binary search tree.", "Discuss ordering and search operations.", "Compare finding the maximum.", "A max heap exposes its maximum at the root; a BST maintains subtree ordering and supports ordered search.", "Mention that heap search for an arbitrary key is O(n)."),
        ("HEA_009", "Output Based", "Easy", "Heap Root", "What is the root of this max heap?", "Output the root value.", "[90, 70, 80, 20, 50]", "90", "The root contains the maximum."),
        ("HEA_010", "Output Based", "Medium", "Heap Child Index", "For a zero-based array heap, what is the left child index of node index 3?", "Output the index.", "left = 2 * i + 1; i = 3", "7", "The left child formula is 2i + 1.")
    ]),
    "graphs": ("Graphs", [
        ("GRA_001", "Coding", "Easy", "Count Graph Vertices and Edges", "Read an undirected graph and count its vertices and edges.", "Input V, E, then E edge pairs. Output V and E.", "4 3 | 0 1 | 1 2 | 2 3", "4 3", "Count each supplied undirected edge once."),
        ("GRA_002", "Coding", "Easy", "Breadth First Search", "Perform BFS from a given starting vertex in an undirected graph.", "Input V, E, edges, and source. Output BFS order.", "4 3 | 0 1 | 0 2 | 1 3 | source 0", "0 1 2 3", "Use a queue and visited array."),
        ("GRA_003", "Coding", "Medium", "Depth First Search", "Perform DFS from a given starting vertex.", "Input graph and source. Output DFS order using ascending neighbor order.", "4 3 | 0 1 | 0 2 | 1 3 | source 0", "0 1 3 2", "Use recursion or an explicit stack."),
        ("GRA_004", "Coding", "Hard", "Dijkstra Shortest Paths", "Find shortest distances from a source in a weighted graph with non-negative edge weights.", "Input V, E, weighted edges, and source. Output distances.", "3 3 | 0 1 4 | 0 2 1 | 2 1 2 | source 0", "0 3 1", "Use a min priority queue and relax edges."),
        ("GRA_005", "MCQ", "Easy", "Graph Representation", "Which representation stores the neighbors of each vertex?", "Choose the correct option.", "A) Adjacency list | B) Stack frame | C) Sorted string | D) Recursion tree", "A", "An adjacency list stores each vertex's neighbors."),
        ("GRA_006", "MCQ", "Medium", "Dijkstra Requirement", "What is the standard edge-weight requirement for Dijkstra's algorithm?", "Choose the correct option.", "A) Non-negative weights | B) All weights negative | C) All weights equal to zero | D) Graph must be complete", "A", "Dijkstra's algorithm assumes non-negative edge weights."),
        ("GRA_007", "Theory and Interview", "Easy", "Directed vs Undirected Graph", "Explain the difference between directed and undirected graphs.", "Give one example of each.", "Consider a one-way road and a two-way road.", "Directed edges have orientation; undirected edges can be traversed both ways.", "Mention how adjacency representation differs."),
        ("GRA_008", "Theory and Interview", "Medium", "BFS vs DFS", "Compare BFS and DFS.", "Discuss data structures and a typical use case for each.", "Consider shortest paths in an unweighted graph.", "BFS uses a queue and finds shortest unweighted distances; DFS explores deeply and supports cycle and connectivity analysis.", "Both take O(V + E) with adjacency lists."),
        ("GRA_009", "Output Based", "Easy", "Degree of Vertex", "What is the degree of vertex 1 in this undirected graph?", "Output the degree.", "Edges: (0,1), (1,2), (1,3), (2,3)", "3", "Degree counts incident edges."),
        ("GRA_010", "Output Based", "Medium", "BFS Queue", "Which vertex is removed first after starting BFS at vertex 0?", "Output the vertex.", "Queue initially contains only 0.", "0", "BFS processes vertices in FIFO order.")
    ]),
    "greedy": ("Greedy Algorithms", [
        ("GRE_001", "Coding", "Easy", "Activity Selection", "Select the maximum number of mutually compatible activities.", "Input activity start and finish times. Output the selected count.", "Activities: (1,2), (3,4), (0,6), (5,7)", "3", "Sort by finishing time and select compatible activities."),
        ("GRE_002", "Coding", "Easy", "Minimum Coins for Canonical Denominations", "Find the minimum number of coins for a target using denominations 1, 5, and 10.", "Input target. Output the number of coins.", "28", "6", "Repeatedly take the largest denomination not exceeding the remaining amount."),
        ("GRE_003", "Coding", "Medium", "Fractional Knapsack", "Maximize value in a knapsack when fractions of items are allowed.", "Input items with weights and values and capacity. Output maximum value.", "Items (weight,value): (10,60), (20,100), (30,120); capacity 50", "240", "Sort by value-to-weight ratio and take fractions if needed."),
        ("GRE_004", "Coding", "Hard", "Kruskal Minimum Spanning Tree", "Find the minimum spanning tree weight of a connected weighted undirected graph.", "Input vertices and weighted edges. Output MST total weight.", "4 5 | 0 1 10 | 0 2 6 | 0 3 5 | 1 3 15 | 2 3 4", "19", "Sort edges and use disjoint set union."),
        ("GRE_005", "MCQ", "Easy", "Greedy Choice", "What is the basic idea of a greedy algorithm?", "Choose the correct option.", "A) Make a locally optimal choice | B) Try every possible answer | C) Always use recursion | D) Sort in descending order only", "A", "A greedy algorithm commits to a locally best choice."),
        ("GRE_006", "MCQ", "Medium", "Greedy Correctness", "What must be established to prove a greedy algorithm is optimal?", "Choose the correct option.", "A) Greedy-choice property and optimal substructure | B) Only that it compiles | C) That input is always sorted | D) That it uses a heap", "A", "The proof must show local choices can lead to a global optimum."),
        ("GRE_007", "Theory and Interview", "Easy", "Greedy vs Dynamic Programming", "Compare greedy algorithms and dynamic programming.", "Explain how each makes decisions.", "Use a coin-change problem as an example.", "Greedy makes immediate choices; DP compares stored subproblem results.", "Mention that greedy is not optimal for every problem."),
        ("GRE_008", "Theory and Interview", "Medium", "Activity Selection Proof", "Why does selecting the compatible activity with earliest finish time work?", "Give an exchange-argument outline.", "Compare any optimal first activity with the earliest-finishing activity.", "Replacing the first activity with the earliest-finishing one leaves at least as much time for remaining activities.", "Explain why this does not reduce the number of activities."),
        ("GRE_009", "Output Based", "Easy", "Greedy Coin Selection", "How many coins are selected for amount 18 using denominations 10, 5, and 1?", "Output the number of coins.", "18", "5", "The selection is 10 + 5 + 1 + 1 + 1."),
        ("GRE_010", "Output Based", "Medium", "Activity Compatibility", "Can an activity starting at time 5 be selected after one finishing at time 5, if touching endpoints are allowed?", "Output YES or NO.", "Previous finish = 5; next start = 5", "YES", "The compatibility condition is start greater than or equal to previous finish.")
    ]),
    "dynamic-programming": ("Dynamic Programming", [
        ("DP_001", "Coding", "Easy", "Fibonacci Using DP", "Find the nth Fibonacci number using bottom-up dynamic programming.", "Input n. Output F(n), where F(0)=0 and F(1)=1.", "6", "8", "Store or iteratively maintain the previous two values."),
        ("DP_002", "Coding", "Easy", "Climbing Stairs", "Count ways to climb n steps when one or two steps can be taken at a time.", "Input n. Output the number of ways.", "4", "5", "Use ways(n) = ways(n-1) + ways(n-2)."),
        ("DP_003", "Coding", "Medium", "Minimum Cost Climbing Stairs", "Find the minimum cost to reach the top when you may climb one or two steps.", "Input n and costs. Output the minimum total cost.", "3 | 10 15 20", "15", "Use DP states for the minimum cost to reach each step."),
        ("DP_004", "Coding", "Hard", "0/1 Knapsack", "Find the maximum value obtainable without exceeding capacity when each item can be used once.", "Input item count, weights, values, and capacity. Output maximum value.", "3 | weights 1 3 4 | values 15 20 30 | capacity 4", "35", "Use one-dimensional DP and update capacity in descending order."),
        ("DP_005", "MCQ", "Easy", "Memoization", "What is memoization in dynamic programming?", "Choose the correct option.", "A) Store results of solved subproblems | B) Sort input first | C) Remove base cases | D) Repeat every calculation", "A", "Memoization caches results to avoid repeated work."),
        ("DP_006", "MCQ", "Medium", "Overlapping Subproblems", "Which property means the same smaller subproblems are solved repeatedly?", "Choose the correct option.", "A) Overlapping subproblems | B) Greedy choice | C) Graph connectivity | D) Stability", "A", "Dynamic programming reuses solutions to overlapping subproblems."),
        ("DP_007", "Theory and Interview", "Easy", "Dynamic Programming", "What is dynamic programming and when is it useful?", "Explain overlapping subproblems and optimal substructure.", "Use Fibonacci as a simple example.", "DP stores reusable subproblem results and is useful when optimal substructure and overlapping subproblems exist.", "Distinguish memoization and tabulation."),
        ("DP_008", "Theory and Interview", "Medium", "0/1 vs Unbounded Knapsack", "Explain the difference between 0/1 and unbounded knapsack.", "Discuss whether an item may be reused.", "Consider capacity-based DP.", "0/1 allows each item once; unbounded permits repeated use.", "Explain descending versus ascending capacity updates in one-dimensional DP."),
        ("DP_009", "Output Based", "Easy", "DP Table Value", "What is printed by this Python code?", "Output the result.", "dp = [0, 1, 1, 2, 3]; print(dp[4])", "3", "The fifth entry is at index four."),
        ("DP_010", "Output Based", "Medium", "LCS Length", "What is the LCS length of ABC and AC?", "Output the length.", "First string: ABC; second string: AC", "2", "The common subsequence is AC.")
    ])
}

def make_question(topic_slug, topic_name, item):
    qid, qtype, difficulty, title, statement, input_format, sample_input, sample_output, explanation = item

    question = {
        "questionId": qid,
        "topicId": "DSA_" + topic_slug.upper().replace("-", "_"),
        "topicSlug": topic_slug,
        "topicName": topic_name,
        "type": qtype,
        "difficulty": difficulty,
        "title": title,
        "description": statement,
        "inputFormat": input_format,
        "sampleInput": sample_input,
        "sampleOutput": sample_output,
        "explanation": explanation
    }

    if qtype == "Coding":
        question.update({
            "constraints": [
                "Use valid input within the stated problem requirements.",
                "Handle boundary cases such as the smallest valid input."
            ],
            "testCases": [
                {
                    "input": sample_input,
                    "expectedOutput": sample_output,
                    "isSample": True
                }
            ],
            "solutionRequired": True
        })
    else:
        question["solutionRequired"] = False

    return question

for slug, (topic_name, items) in TOPICS.items():
    if len(items) != 10:
        raise ValueError(f"{slug} must contain exactly 10 questions")

    questions = [make_question(slug, topic_name, item) for item in items]

    output = {
        "topicId": "DSA_" + slug.upper().replace("-", "_"),
        "topicSlug": slug,
        "topicName": topic_name,
        "questions": questions
    }

    path = Path("resources/dsa/questions") / f"{slug}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print(f"CREATED: {path} | Questions: {len(questions)}")

print("TOTAL NEW QUESTION BANKS:", len(TOPICS))
print("TOTAL NEW QUESTIONS:", sum(len(items) for _, items in TOPICS.values()))
print("DSA QUESTION BANKS GENERATED")
