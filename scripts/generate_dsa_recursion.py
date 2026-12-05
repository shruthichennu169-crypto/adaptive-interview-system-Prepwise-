import json
from pathlib import Path

lessons = [
    {
        "lessonId": "RECURSION_01",
        "title": "Recursion Fundamentals",
        "sequence": 1,
        "difficulty": "Easy",
        "explanation": "Recursion is a programming technique in which a function calls itself to solve a smaller version of the same problem. Every recursive function needs a base case to stop the calls.",
        "keyPoints": [
            "A recursive function calls itself.",
            "Each call should solve a smaller subproblem.",
            "The base case stops recursion.",
            "Without a base case, recursion may continue until a stack overflow occurs."
        ],
        "pseudocode": "FUNCTION factorial(n)\\n    IF n <= 1\\n        RETURN 1\\n    RETURN n * factorial(n - 1)",
        "example": {
            "input": "5",
            "output": "120",
            "explanation": "factorial(5) = 5 * 4 * 3 * 2 * 1 = 120"
        },
        "implementations": {
            "Java": "public class Main {\\n    static int factorial(int n) {\\n        if (n <= 1) return 1;\\n        return n * factorial(n - 1);\\n    }\\n    public static void main(String[] args) {\\n        System.out.println(factorial(5));\\n    }\\n}",
            "Python": "def factorial(n):\\n    if n <= 1:\\n        return 1\\n    return n * factorial(n - 1)\\n\\nprint(factorial(5))",
            "C": "#include <stdio.h>\\n\\nint factorial(int n) {\\n    if (n <= 1) return 1;\\n    return n * factorial(n - 1);\\n}\\n\\nint main(void) {\\n    printf(\"%d\\\\n\", factorial(5));\\n    return 0;\\n}"
        },
        "complexity": {"time": "O(n)", "space": "O(n)"},
        "commonMistakes": [
            "Forgetting the base case.",
            "Not reducing the input in the recursive call.",
            "Assuming recursive calls use no extra memory."
        ]
    },
    {
        "lessonId": "RECURSION_02",
        "title": "Base Case and Recursive Case",
        "sequence": 2,
        "difficulty": "Easy",
        "explanation": "A recursive solution has two important parts. The base case handles the smallest problem directly. The recursive case reduces the problem and calls the function again.",
        "keyPoints": [
            "The base case prevents infinite recursion.",
            "The recursive case must move toward the base case.",
            "Check boundary inputs carefully.",
            "Trace calls to understand the return process."
        ],
        "pseudocode": "FUNCTION sumToN(n)\\n    IF n <= 0\\n        RETURN 0\\n    RETURN n + sumToN(n - 1)",
        "example": {
            "input": "4",
            "output": "10",
            "explanation": "sumToN(4) = 4 + 3 + 2 + 1 + 0 = 10"
        },
        "implementations": {
            "Java": "public class Main {\\n    static int sumToN(int n) {\\n        if (n <= 0) return 0;\\n        return n + sumToN(n - 1);\\n    }\\n    public static void main(String[] args) {\\n        System.out.println(sumToN(4));\\n    }\\n}",
            "Python": "def sum_to_n(n):\\n    if n <= 0:\\n        return 0\\n    return n + sum_to_n(n - 1)\\n\\nprint(sum_to_n(4))",
            "C": "#include <stdio.h>\\n\\nint sumToN(int n) {\\n    if (n <= 0) return 0;\\n    return n + sumToN(n - 1);\\n}\\n\\nint main(void) {\\n    printf(\"%d\\\\n\", sumToN(4));\\n    return 0;\\n}"
        },
        "complexity": {"time": "O(n)", "space": "O(n)"},
        "commonMistakes": [
            "Using an incorrect base-case condition.",
            "Making a recursive call with the same input.",
            "Ignoring zero and negative input cases."
        ]
    },
    {
        "lessonId": "RECURSION_03",
        "title": "Recursion vs Iteration",
        "sequence": 3,
        "difficulty": "Easy",
        "explanation": "Iteration repeats instructions using loops, while recursion repeats work through function calls. Both can solve many of the same problems, but recursion uses call-stack memory.",
        "keyPoints": [
            "Loops usually use less call-stack memory.",
            "Recursion can make divide-and-conquer problems easier to express.",
            "Recursive calls have function-call overhead.",
            "Choose the approach that is clear and safe for the input size."
        ],
        "pseudocode": "ITERATIVE FACTORIAL:\\n    result = 1\\n    FOR i = 2 TO n\\n        result = result * i\\n    RETURN result\\n\\nRECURSIVE FACTORIAL:\\n    IF n <= 1 RETURN 1\\n    RETURN n * factorial(n - 1)",
        "example": {
            "input": "5",
            "output": "120",
            "explanation": "Both iterative and recursive factorial calculate the same result."
        },
        "implementations": {
            "Java": "public class Main {\\n    static long iterativeFactorial(int n) {\\n        long result = 1;\\n        for (int i = 2; i <= n; i++) result *= i;\\n        return result;\\n    }\\n    static long recursiveFactorial(int n) {\\n        if (n <= 1) return 1;\\n        return n * recursiveFactorial(n - 1);\\n    }\\n    public static void main(String[] args) {\\n        System.out.println(iterativeFactorial(5));\\n        System.out.println(recursiveFactorial(5));\\n    }\\n}",
            "Python": "def iterative_factorial(n):\\n    result = 1\\n    for i in range(2, n + 1):\\n        result *= i\\n    return result\\n\\ndef recursive_factorial(n):\\n    if n <= 1:\\n        return 1\\n    return n * recursive_factorial(n - 1)\\n\\nprint(iterative_factorial(5))\\nprint(recursive_factorial(5))",
            "C": "#include <stdio.h>\\n\\nlong long iterativeFactorial(int n) {\\n    long long result = 1;\\n    for (int i = 2; i <= n; i++) result *= i;\\n    return result;\\n}\\n\\nlong long recursiveFactorial(int n) {\\n    if (n <= 1) return 1;\\n    return n * recursiveFactorial(n - 1);\\n}\\n\\nint main(void) {\\n    printf(\"%lld\\\\n\", iterativeFactorial(5));\\n    printf(\"%lld\\\\n\", recursiveFactorial(5));\\n    return 0;\\n}"
        },
        "complexity": {"time": "O(n) for both", "space": "O(1) iterative; O(n) recursive"},
        "commonMistakes": [
            "Assuming recursion is always faster than iteration.",
            "Ignoring stack memory used by recursive calls.",
            "Using recursion for very deep inputs without considering stack limits."
        ]
    },
    {
        "lessonId": "RECURSION_04",
        "title": "Recursive Fibonacci",
        "sequence": 4,
        "difficulty": "Medium",
        "explanation": "The Fibonacci sequence starts with 0 and 1. Each next value is the sum of the previous two values. A simple recursive implementation demonstrates multiple recursive calls, but repeats many calculations.",
        "keyPoints": [
            "F(0) = 0 and F(1) = 1.",
            "F(n) = F(n - 1) + F(n - 2).",
            "Each call creates two smaller calls.",
            "Naive recursion has exponential time complexity.",
            "Memoization can avoid repeated calculations."
        ],
        "pseudocode": "FUNCTION fibonacci(n)\\n    IF n <= 1\\n        RETURN n\\n    RETURN fibonacci(n - 1) + fibonacci(n - 2)",
        "example": {
            "input": "6",
            "output": "8",
            "explanation": "The sequence is 0, 1, 1, 2, 3, 5, 8."
        },
        "implementations": {
            "Java": "public class Main {\\n    static int fibonacci(int n) {\\n        if (n <= 1) return n;\\n        return fibonacci(n - 1) + fibonacci(n - 2);\\n    }\\n    public static void main(String[] args) {\\n        System.out.println(fibonacci(6));\\n    }\\n}",
            "Python": "def fibonacci(n):\\n    if n <= 1:\\n        return n\\n    return fibonacci(n - 1) + fibonacci(n - 2)\\n\\nprint(fibonacci(6))",
            "C": "#include <stdio.h>\\n\\nint fibonacci(int n) {\\n    if (n <= 1) return n;\\n    return fibonacci(n - 1) + fibonacci(n - 2);\\n}\\n\\nint main(void) {\\n    printf(\"%d\\\\n\", fibonacci(6));\\n    return 0;\\n}"
        },
        "complexity": {"time": "O(2^n) approximately", "space": "O(n) call stack"},
        "commonMistakes": [
            "Using incorrect base cases.",
            "Confusing the index with the number of sequence elements.",
            "Assuming naive recursive Fibonacci is efficient for large n."
        ]
    },
    {
        "lessonId": "RECURSION_05",
        "title": "Backtracking Fundamentals",
        "sequence": 5,
        "difficulty": "Medium",
        "explanation": "Backtracking explores possible choices one by one. When a choice cannot lead to a valid solution, the algorithm undoes that choice and tries another. It is commonly used for subsets, permutations, and maze problems.",
        "keyPoints": [
            "Choose an option.",
            "Explore the resulting state recursively.",
            "Undo the choice before exploring another option.",
            "A base case identifies a completed result.",
            "Backtracking may explore many possible combinations."
        ],
        "pseudocode": "FUNCTION generateSubsets(index, current)\\n    IF index == length(array)\\n        PRINT current\\n        RETURN\\n    ADD array[index] TO current\\n    generateSubsets(index + 1, current)\\n    REMOVE LAST ELEMENT FROM current\\n    generateSubsets(index + 1, current)",
        "example": {
            "input": "Array: [1, 2]",
            "output": "[], [1], [2], [1, 2]",
            "explanation": "Each element has two choices: include it or exclude it."
        },
        "implementations": {
            "Java": "import java.util.*;\\n\\npublic class Main {\\n    static void subsets(int[] a, int index, List<Integer> current) {\\n        if (index == a.length) {\\n            System.out.println(current);\\n            return;\\n        }\\n        current.add(a[index]);\\n        subsets(a, index + 1, current);\\n        current.remove(current.size() - 1);\\n        subsets(a, index + 1, current);\\n    }\\n    public static void main(String[] args) {\\n        subsets(new int[]{1, 2}, 0, new ArrayList<>());\\n    }\\n}",
            "Python": "def subsets(a, index, current):\\n    if index == len(a):\\n        print(current)\\n        return\\n    current.append(a[index])\\n    subsets(a, index + 1, current)\\n    current.pop()\\n    subsets(a, index + 1, current)\\n\\nsubsets([1, 2], 0, [])",
            "C": "#include <stdio.h>\\n\\nvoid subsets(int a[], int n, int index, int chosen[], int size) {\\n    if (index == n) {\\n        printf(\"[\");\\n        for (int i = 0; i < size; i++) {\\n            printf(\"%d\", chosen[i]);\\n            if (i + 1 < size) printf(\", \" );\\n        }\\n        printf(\"]\\\\n\");\\n        return;\\n    }\\n    chosen[size] = a[index];\\n    subsets(a, n, index + 1, chosen, size + 1);\\n    subsets(a, n, index + 1, chosen, size);\\n}\\n\\nint main(void) {\\n    int a[] = {1, 2};\\n    int chosen[2];\\n    subsets(a, 2, 0, chosen, 0);\\n    return 0;\\n}"
        },
        "complexity": {"time": "O(2^n) subsets", "space": "O(n) auxiliary recursion path, excluding output"},
        "commonMistakes": [
            "Forgetting to undo a choice before exploring the next branch.",
            "Not copying a current path when storing results.",
            "Underestimating the number of possible subsets."
        ]
    },
    {
        "lessonId": "RECURSION_06",
        "title": "Tower of Hanoi",
        "sequence": 6,
        "difficulty": "Medium",
        "explanation": "Tower of Hanoi is a classic recursive problem. Move all disks from a source rod to a destination rod using an auxiliary rod. Only one disk can be moved at a time, and a larger disk cannot be placed on a smaller disk.",
        "keyPoints": [
            "Move n-1 disks from source to auxiliary.",
            "Move the largest disk from source to destination.",
            "Move n-1 disks from auxiliary to destination.",
            "The minimum number of moves is 2^n - 1."
        ],
        "pseudocode": "FUNCTION hanoi(n, source, auxiliary, destination)\\n    IF n == 1\\n        PRINT source TO destination\\n        RETURN\\n    hanoi(n - 1, source, destination, auxiliary)\\n    PRINT source TO destination\\n    hanoi(n - 1, auxiliary, source, destination)",
        "example": {
            "input": "2 disks, rods A, B, C",
            "output": "A -> B, A -> C, B -> C",
            "explanation": "All disks are moved from rod A to rod C in three valid moves."
        },
        "implementations": {
            "Java": "public class Main {\\n    static void hanoi(int n, char source, char auxiliary, char destination) {\\n        if (n == 1) {\\n            System.out.println(source + \" -> \" + destination);\\n            return;\\n        }\\n        hanoi(n - 1, source, destination, auxiliary);\\n        System.out.println(source + \" -> \" + destination);\\n        hanoi(n - 1, auxiliary, source, destination);\\n    }\\n    public static void main(String[] args) {\\n        hanoi(2, 'A', 'B', 'C');\\n    }\\n}",
            "Python": "def hanoi(n, source, auxiliary, destination):\\n    if n == 1:\\n        print(source, '->', destination)\\n        return\\n    hanoi(n - 1, source, destination, auxiliary)\\n    print(source, '->', destination)\\n    hanoi(n - 1, auxiliary, source, destination)\\n\\nhanoi(2, 'A', 'B', 'C')",
            "C": "#include <stdio.h>\\n\\nvoid hanoi(int n, char source, char auxiliary, char destination) {\\n    if (n == 1) {\\n        printf(\"%c -> %c\\\\n\", source, destination);\\n        return;\\n    }\\n    hanoi(n - 1, source, destination, auxiliary);\\n    printf(\"%c -> %c\\\\n\", source, destination);\\n    hanoi(n - 1, auxiliary, source, destination);\\n}\\n\\nint main(void) {\\n    hanoi(2, 'A', 'B', 'C');\\n    return 0;\\n}"
        },
        "complexity": {"time": "O(2^n)", "space": "O(n) call stack"},
        "commonMistakes": [
            "Using the wrong auxiliary rod in a recursive call.",
            "Moving more than one disk at a time.",
            "Forgetting that the number of moves grows exponentially."
        ]
    }
]

data = {
    "topicId": "recursion",
    "topicName": "Recursion",
    "lessons": lessons
}

for folder in [
    Path("resources/dsa/learning-materials"),
    Path("frontend/public/data/dsa/learning-materials")
]:
    folder.mkdir(parents=True, exist_ok=True)
    output = folder / "recursion.json"
    output.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Generated: {output} | Lessons: {len(lessons)}")

print("Recursion learning materials generated successfully.")

