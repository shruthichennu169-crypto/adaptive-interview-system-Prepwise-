
import json
from pathlib import Path

lessons = [
    {
        "lessonId": "DP_01",
        "title": "Dynamic Programming Fundamentals",
        "explanation": "Dynamic Programming (DP) solves problems by breaking them into smaller overlapping subproblems and storing their results. The two common approaches are memoization (top-down) and tabulation (bottom-up).",
        "keyPoints": [
            "DP is useful when subproblems overlap.",
            "Optimal substructure means smaller solutions help build the final solution.",
            "Memoization stores results during recursion.",
            "Tabulation solves smaller problems first using iteration."
        ],
        "pseudocode": "Create a storage array. Set base cases. Calculate each state using previously stored states. Return the required result.",
        "example": "For Fibonacci, fib(5) = fib(4) + fib(3) = 5.",
        "implementations": {
            "Java": """import java.util.Arrays;

public class Main {
    static int[] memo = new int[6];

    static int fib(int n) {
        if (n <= 1) return n;
        if (memo[n] != -1) return memo[n];
        memo[n] = fib(n - 1) + fib(n - 2);
        return memo[n];
    }

    public static void main(String[] args) {
        Arrays.fill(memo, -1);
        System.out.println(fib(5));
    }
}""",
            "Python": """memo = {}

def fib(n):
    if n <= 1:
        return n
    if n in memo:
        return memo[n]
    memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]

print(fib(5))""",
            "C": """#include <stdio.h>

int memo[6];

int fib(int n) {
    if (n <= 1) return n;
    if (memo[n] != -1) return memo[n];
    memo[n] = fib(n - 1) + fib(n - 2);
    return memo[n];
}

int main() {
    for (int i = 0; i < 6; i++) memo[i] = -1;
    printf("%d\\n", fib(5));
    return 0;
}"""
        },
        "complexity": {
            "time": "O(n)",
            "space": "O(n)"
        },
        "commonMistakes": [
            "Forgetting base cases.",
            "Not storing already calculated results.",
            "Confusing memoization with tabulation."
        ]
    },
    {
        "lessonId": "DP_02",
        "title": "Fibonacci Using Dynamic Programming",
        "explanation": "The Fibonacci sequence starts with 0 and 1. Each next number is the sum of the previous two numbers. Dynamic Programming avoids repeated calculations by storing previous results.",
        "keyPoints": [
            "Base cases are F(0) = 0 and F(1) = 1.",
            "Each next value is the sum of the previous two.",
            "Tabulation uses an iterative approach.",
            "Time complexity is O(n)."
        ],
        "pseudocode": "Set previous values to 0 and 1. Repeat from 2 to n, calculate their sum and update the previous values.",
        "example": "For n = 6, the sequence is 0, 1, 1, 2, 3, 5, 8. The answer is 8.",
        "implementations": {
            "Java": """import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        int a = 0, b = 1;
        if (n == 0) {
            System.out.println(0);
            return;
        }

        for (int i = 2; i <= n; i++) {
            int c = a + b;
            a = b;
            b = c;
        }
        System.out.println(b);
    }
}""",
            "Python": """n = int(input())

a, b = 0, 1
if n == 0:
    print(0)
else:
    for i in range(2, n + 1):
        a, b = b, a + b
    print(b)""",
            "C": """#include <stdio.h>

int main() {
    int n;
    scanf("%d", &n);

    int a = 0, b = 1;
    if (n == 0) {
        printf("0\\n");
        return 0;
    }

    for (int i = 2; i <= n; i++) {
        int c = a + b;
        a = b;
        b = c;
    }

    printf("%d\\n", b);
    return 0;
}"""
        },
        "complexity": {
            "time": "O(n)",
            "space": "O(1)"
        },
        "commonMistakes": [
            "Using incorrect base cases.",
            "Updating variables in the wrong order.",
            "Not handling n = 0."
        ]
    },
    {
        "lessonId": "DP_03",
        "title": "Climbing Stairs Problem",
        "explanation": "A person is climbing a staircase with n steps. They can climb either one or two steps at a time. The task is to count the number of distinct ways to reach the top.",
        "keyPoints": [
            "For one step, there is one way.",
            "For two steps, there are two ways.",
            "ways(n) = ways(n-1) + ways(n-2).",
            "This follows the Fibonacci pattern."
        ],
        "pseudocode": "If n is 1 return 1. If n is 2 return 2. Start with two previous counts and calculate the next count until n.",
        "example": "For n = 4, the possible ways are 5.",
        "implementations": {
            "Java": """import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();

        if (n <= 2) {
            System.out.println(n);
            return;
        }

        int a = 1, b = 2;
        for (int i = 3; i <= n; i++) {
            int c = a + b;
            a = b;
            b = c;
        }
        System.out.println(b);
    }
}""",
            "Python": """n = int(input())

if n <= 2:
    print(n)
else:
    a, b = 1, 2
    for i in range(3, n + 1):
        a, b = b, a + b
    print(b)""",
            "C": """#include <stdio.h>

int main() {
    int n;
    scanf("%d", &n);

    if (n <= 2) {
        printf("%d\\n", n);
        return 0;
    }

    int a = 1, b = 2;
    for (int i = 3; i <= n; i++) {
        int c = a + b;
        a = b;
        b = c;
    }

    printf("%d\\n", b);
    return 0;
}"""
        },
        "complexity": {
            "time": "O(n)",
            "space": "O(1)"
        },
        "commonMistakes": [
            "Using incorrect starting values.",
            "Forgetting the special cases n = 1 and n = 2.",
            "Counting repeated step sequences as different when order matters."
        ]
    },
    {
        "lessonId": "DP_04",
        "title": "0/1 Knapsack Problem",
        "explanation": "Given items with weights and values, choose items to maximize total value without exceeding the knapsack capacity. Each item can either be selected once or not selected.",
        "keyPoints": [
            "Each item has a weight and a value.",
            "An item cannot be selected more than once.",
            "DP compares including and excluding an item.",
            "Process capacities in descending order when using a one-dimensional array."
        ],
        "pseudocode": "Create dp from capacity 0 to W, initially zero. For each item, update capacities from W down to its weight using the maximum of the old value and the value obtained by including the item.",
        "example": "Weights [1, 3, 4], values [15, 20, 30], capacity 4. Maximum value is 35.",
        "implementations": {
            "Java": """public class Main {
    public static void main(String[] args) {
        int[] weight = {1, 3, 4};
        int[] value = {15, 20, 30};
        int capacity = 4;

        int[] dp = new int[capacity + 1];

        for (int i = 0; i < weight.length; i++) {
            for (int w = capacity; w >= weight[i]; w--) {
                dp[w] = Math.max(
                    dp[w],
                    value[i] + dp[w - weight[i]]
                );
            }
        }

        System.out.println(dp[capacity]);
    }
}""",
            "Python": """weights = [1, 3, 4]
values = [15, 20, 30]
capacity = 4

dp = [0] * (capacity + 1)

for i in range(len(weights)):
    for w in range(capacity, weights[i] - 1, -1):
        dp[w] = max(
            dp[w],
            values[i] + dp[w - weights[i]]
        )

print(dp[capacity])""",
            "C": """#include <stdio.h>

int main() {
    int weight[] = {1, 3, 4};
    int value[] = {15, 20, 30};
    int n = 3, capacity = 4;
    int dp[5] = {0};

    for (int i = 0; i < n; i++) {
        for (int w = capacity; w >= weight[i]; w--) {
            int include = value[i] + dp[w - weight[i]];
            if (include > dp[w]) {
                dp[w] = include;
            }
        }
    }

    printf("%d\\n", dp[capacity]);
    return 0;
}"""
        },
        "complexity": {
            "time": "O(n * W)",
            "space": "O(W)"
        },
        "commonMistakes": [
            "Updating capacity in ascending order for 0/1 Knapsack.",
            "Selecting an item more than once.",
            "Ignoring the capacity constraint."
        ]
    },
    {
        "lessonId": "DP_05",
        "title": "Longest Common Subsequence",
        "explanation": "The Longest Common Subsequence (LCS) is the longest sequence of characters that appears in two strings in the same relative order. The characters do not need to be adjacent.",
        "keyPoints": [
            "A subsequence preserves character order.",
            "Matching characters extend the previous diagonal result.",
            "Non-matching characters use the maximum of two neighboring states.",
            "A two-dimensional DP table is commonly used."
        ],
        "pseudocode": "Create a table dp of size (m+1) by (n+1). If characters match, use 1 + diagonal value. Otherwise, use the maximum of the top and left values. Return dp[m][n].",
        "example": "For ABCDGH and AEDFHR, one longest common subsequence is ADH, with length 3.",
        "implementations": {
            "Java": """public class Main {
    public static void main(String[] args) {
        String a = "ABCDGH";
        String b = "AEDFHR";

        int m = a.length(), n = b.length();
        int[][] dp = new int[m + 1][n + 1];

        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (a.charAt(i - 1) == b.charAt(j - 1)) {
                    dp[i][j] = 1 + dp[i - 1][j - 1];
                } else {
                    dp[i][j] = Math.max(
                        dp[i - 1][j], dp[i][j - 1]
                    );
                }
            }
        }

        System.out.println(dp[m][n]);
    }
}""",
            "Python": """a = "ABCDGH"
b = "AEDFHR"

m, n = len(a), len(b)
dp = [[0] * (n + 1) for _ in range(m + 1)]

for i in range(1, m + 1):
    for j in range(1, n + 1):
        if a[i - 1] == b[j - 1]:
            dp[i][j] = 1 + dp[i - 1][j - 1]
        else:
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

print(dp[m][n])""",
            "C": """#include <stdio.h>
#include <string.h>

int main() {
    char a[] = "ABCDGH";
    char b[] = "AEDFHR";

    int m = strlen(a), n = strlen(b);
    int dp[20][20] = {0};

    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            if (a[i - 1] == b[j - 1]) {
                dp[i][j] = 1 + dp[i - 1][j - 1];
            } else {
                int top = dp[i - 1][j];
                int left = dp[i][j - 1];
                dp[i][j] = top > left ? top : left;
            }
        }
    }

    printf("%d\\n", dp[m][n]);
    return 0;
}"""
        },
        "complexity": {
            "time": "O(m * n)",
            "space": "O(m * n)"
        },
        "commonMistakes": [
            "Confusing a subsequence with a substring.",
            "Using incorrect character indexes.",
            "Forgetting the zero-initialized base row and column."
        ]
    },
    {
        "lessonId": "DP_06",
        "title": "Longest Increasing Subsequence",
        "explanation": "The Longest Increasing Subsequence (LIS) is the longest subsequence in which every next element is greater than the previous element. The elements do not need to be adjacent.",
        "keyPoints": [
            "A subsequence preserves the original order.",
            "Every element can start an increasing subsequence of length 1.",
            "Compare each element with all earlier elements.",
            "The basic DP solution takes O(n squared) time."
        ],
        "pseudocode": "Initialize dp[i] = 1 for every element. For each i, check all j before i. If arr[j] is smaller than arr[i], update dp[i] to the maximum of its current value and dp[j] + 1. Return the maximum dp value.",
        "example": "For [10, 9, 2, 5, 3, 7, 101, 18], one LIS is [2, 3, 7, 18], with length 4.",
        "implementations": {
            "Java": """public class Main {
    public static void main(String[] args) {
        int[] arr = {10, 9, 2, 5, 3, 7, 101, 18};
        int n = arr.length;

        int[] dp = new int[n];
        int answer = 1;

        for (int i = 0; i < n; i++) {
            dp[i] = 1;
            for (int j = 0; j < i; j++) {
                if (arr[j] < arr[i]) {
                    dp[i] = Math.max(dp[i], dp[j] + 1);
                }
            }
            answer = Math.max(answer, dp[i]);
        }

        System.out.println(answer);
    }
}""",
            "Python": """arr = [10, 9, 2, 5, 3, 7, 101, 18]
n = len(arr)

dp = [1] * n

for i in range(n):
    for j in range(i):
        if arr[j] < arr[i]:
            dp[i] = max(dp[i], dp[j] + 1)

print(max(dp) if n > 0 else 0)""",
            "C": """#include <stdio.h>

int main() {
    int arr[] = {10, 9, 2, 5, 3, 7, 101, 18};
    int n = sizeof(arr) / sizeof(arr[0]);

    int dp[8];
    int answer = 0;

    for (int i = 0; i < n; i++) {
        dp[i] = 1;

        for (int j = 0; j < i; j++) {
            if (arr[j] < arr[i] && dp[j] + 1 > dp[i]) {
                dp[i] = dp[j] + 1;
            }
        }

        if (dp[i] > answer) {
            answer = dp[i];
        }
    }

    printf("%d\\n", answer);
    return 0;
}"""
        },
        "complexity": {
            "time": "O(n^2)",
            "space": "O(n)"
        },
        "commonMistakes": [
            "Confusing subsequence with subarray.",
            "Using <= instead of < for a strictly increasing sequence.",
            "Forgetting to initialize each DP value to 1."
        ]
    }
]

data = {
    "topicId": "DSA_DYNAMIC_PROGRAMMING",
    "topicSlug": "dynamic-programming",
    "topicName": "Dynamic Programming",
    "lessons": lessons
}

targets = [
    Path("resources/dsa/learning-materials/dynamic-programming.json"),
    Path("frontend/public/data/dsa/learning-materials/dynamic-programming.json")
]

for path in targets:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"CREATED: {path}")

print("Total lessons:", len(lessons))
print("Languages: Java, Python, C")
print("DYNAMIC PROGRAMMING LEARNING MATERIALS GENERATED")
