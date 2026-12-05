import json
from pathlib import Path

lessons = [
    {
        "lessonId": "HASHING_01",
        "title": "Hashing Fundamentals",
        "sequence": 1,
        "difficulty": "Easy",
        "explanation": "Hashing is a technique used to store and retrieve data efficiently. A hash function converts a key into an index in a hash table. Hash tables are commonly used for fast searching, insertion, and deletion.",
        "keyPoints": [
            "A hash function maps a key to an index.",
            "A hash table stores key-value pairs.",
            "Average search, insertion, and deletion can take O(1) time.",
            "Collisions occur when different keys map to the same index."
        ],
        "pseudocode": """CREATE an empty hash map
INSERT key and value
CHECK whether a key exists
RETRIEVE the value using its key""",
        "example": {
            "input": "Insert (101, Alice), (102, Bob)",
            "output": "101 -> Alice, 102 -> Bob",
            "explanation": "Each key is associated with its corresponding value in the hash map."
        },
        "implementations": {
            "Java": """import java.util.*;

public class Main {
    public static void main(String[] args) {
        HashMap<Integer, String> map = new HashMap<>();
        map.put(101, "Alice");
        map.put(102, "Bob");

        System.out.println(map.get(101));
        System.out.println(map.containsKey(102));
    }
}""",
            "Python": """student = {
    101: "Alice",
    102: "Bob"
}

print(student[101])
print(102 in student)""",
            "C": """#include <stdio.h>

int main(void) {
    int keys[] = {101, 102};
    char *values[] = {"Alice", "Bob"};

    for (int i = 0; i < 2; i++) {
        printf("%d -> %s\\n", keys[i], values[i]);
    }
    return 0;
}"""
        },
        "complexity": {"time": "Average O(1) for lookup, insertion and deletion", "space": "O(n)"},
        "commonMistakes": [
            "Assuming every hash operation always takes O(1).",
            "Forgetting that collisions are possible.",
            "Confusing a hash function with the hash table itself."
        ]
    },
    {
        "lessonId": "HASHING_02",
        "title": "Hash Functions and Collisions",
        "sequence": 2,
        "difficulty": "Easy",
        "explanation": "A hash function converts a key into a table index. A collision occurs when two different keys produce the same index. A simple hash function for integer keys is key modulo table size.",
        "keyPoints": [
            "A hash function should distribute keys across the table.",
            "The modulo operation is commonly used for integer keys.",
            "Different keys can produce the same index.",
            "A collision resolution technique is needed."
        ],
        "pseudocode": """FUNCTION hash(key, tableSize)
    RETURN key MOD tableSize

index = hash(key, tableSize)""",
        "example": {
            "input": "Keys: 12, 22, 32; table size: 10",
            "output": "All three keys map to index 2",
            "explanation": "12 % 10, 22 % 10 and 32 % 10 all produce 2, creating collisions."
        },
        "implementations": {
            "Java": """public class Main {
    static int hash(int key, int size) {
        return Math.floorMod(key, size);
    }

    public static void main(String[] args) {
        int[] keys = {12, 22, 32};
        for (int key : keys) {
            System.out.println(hash(key, 10));
        }
    }
}""",
            "Python": """def hash_index(key, size):
    return key % size

keys = [12, 22, 32]

for key in keys:
    print(hash_index(key, 10))""",
            "C": """#include <stdio.h>

int hashIndex(int key, int size) {
    return ((key % size) + size) % size;
}

int main(void) {
    int keys[] = {12, 22, 32};

    for (int i = 0; i < 3; i++) {
        printf("%d\\n", hashIndex(keys[i], 10));
    }
    return 0;
}"""
        },
        "complexity": {"time": "O(1) per hash calculation", "space": "O(1)"},
        "commonMistakes": [
            "Assuming different keys always produce different indexes.",
            "Using a table size of zero.",
            "Ignoring negative keys when implementing modulo-based hashing."
        ]
    },
    {
        "lessonId": "HASHING_03",
        "title": "Collision Handling Using Chaining",
        "sequence": 3,
        "difficulty": "Medium",
        "explanation": "Separate chaining handles collisions by storing multiple entries at the same table index, commonly using a linked list. When keys produce the same index, they are placed in the same chain.",
        "keyPoints": [
            "Each table index stores a collection of entries.",
            "Colliding keys are stored in the same chain.",
            "Linked lists are a common implementation.",
            "Performance depends on the number of collisions."
        ],
        "pseudocode": """INSERT(key)
    index = hash(key)
    ADD key TO chain[index]

SEARCH(key)
    index = hash(key)
    SEARCH chain[index]""",
        "example": {
            "input": "Insert keys 12, 22, 32 into a table of size 10",
            "output": "Index 2: 12 -> 22 -> 32",
            "explanation": "All three keys map to index 2 and are stored in the same chain."
        },
        "implementations": {
            "Java": """import java.util.*;

public class Main {
    public static void main(String[] args) {
        Map<Integer, List<Integer>> table = new HashMap<>();
        int[] keys = {12, 22, 32};

        for (int key : keys) {
            int index = key % 10;
            table.computeIfAbsent(index, k -> new ArrayList<>()).add(key);
        }

        System.out.println(table.get(2));
    }
}""",
            "Python": """table = {}
keys = [12, 22, 32]

for key in keys:
    index = key % 10
    table.setdefault(index, []).append(key)

print(table[2])""",
            "C": """#include <stdio.h>

#define SIZE 10
#define MAX_KEYS 10

int main(void) {
    int table[SIZE][MAX_KEYS] = {0};
    int count[SIZE] = {0};
    int keys[] = {12, 22, 32};

    for (int i = 0; i < 3; i++) {
        int index = keys[i] % SIZE;
        table[index][count[index]++] = keys[i];
    }

    for (int i = 0; i < count[2]; i++) {
        printf("%d ", table[2][i]);
    }
    printf("\\n");
    return 0;
}"""
        },
        "complexity": {"time": "Average O(1) insertion and lookup; worst-case O(n)", "space": "O(n + table size)"},
        "commonMistakes": [
            "Overwriting an existing entry instead of adding to its chain.",
            "Searching only the first entry in a chain.",
            "Ignoring the possibility of long chains."
        ]
    },
    {
        "lessonId": "HASHING_04",
        "title": "Open Addressing and Linear Probing",
        "sequence": 4,
        "difficulty": "Medium",
        "explanation": "Open addressing stores all keys directly inside the hash table. When a collision occurs, linear probing checks the next available positions until an empty slot is found.",
        "keyPoints": [
            "All entries are stored inside the table.",
            "Linear probing checks consecutive positions.",
            "The next position is calculated using (index + 1) modulo table size.",
            "A full table must be handled safely.",
            "Deletion requires special handling in a complete implementation."
        ],
        "pseudocode": """FUNCTION insert(key)
    index = hash(key)

    WHILE table[index] is occupied
        index = (index + 1) MOD tableSize

    table[index] = key""",
        "example": {
            "input": "Insert 12, 22, 32 into an empty table of size 10",
            "output": "Index 2: 12, Index 3: 22, Index 4: 32",
            "explanation": "All keys initially map to index 2. Linear probing places each new key in the next free position."
        },
        "implementations": {
            "Java": """public class Main {
    static void insert(int[] table, int key) {
        int size = table.length;
        int index = Math.floorMod(key, size);
        int checked = 0;

        while (checked < size && table[index] != -1) {
            index = (index + 1) % size;
            checked++;
        }

        if (checked == size) {
            System.out.println("Table is full");
            return;
        }

        table[index] = key;
    }

    public static void main(String[] args) {
        int[] table = new int[10];
        java.util.Arrays.fill(table, -1);

        insert(table, 12);
        insert(table, 22);
        insert(table, 32);

        for (int i = 0; i < table.length; i++) {
            if (table[i] != -1)
                System.out.println(i + " -> " + table[i]);
        }
    }
}""",
            "Python": """def insert(table, key):
    size = len(table)
    index = key % size

    for _ in range(size):
        if table[index] is None:
            table[index] = key
            return
        index = (index + 1) % size

    print("Table is full")

table = [None] * 10

for key in [12, 22, 32]:
    insert(table, key)

for index, value in enumerate(table):
    if value is not None:
        print(index, "->", value)""",
            "C": """#include <stdio.h>

#define SIZE 10

void insert(int table[], int key) {
    int index = ((key % SIZE) + SIZE) % SIZE;

    for (int i = 0; i < SIZE; i++) {
        if (table[index] == -1) {
            table[index] = key;
            return;
        }
        index = (index + 1) % SIZE;
    }

    printf("Table is full\\n");
}

int main(void) {
    int table[SIZE];
    for (int i = 0; i < SIZE; i++) table[i] = -1;

    insert(table, 12);
    insert(table, 22);
    insert(table, 32);

    for (int i = 0; i < SIZE; i++) {
        if (table[i] != -1)
            printf("%d -> %d\\n", i, table[i]);
    }
    return 0;
}"""
        },
        "complexity": {"time": "Average O(1), worst-case O(n)", "space": "O(table size)"},
        "commonMistakes": [
            "Forgetting to wrap around using modulo.",
            "Not checking whether the table is full.",
            "Treating a deleted slot as an ordinary empty slot in a full implementation."
        ]
    },
    {
        "lessonId": "HASHING_05",
        "title": "Frequency Counting Using Hash Maps",
        "sequence": 5,
        "difficulty": "Easy",
        "explanation": "A frequency map stores each distinct element and the number of times it appears. It is useful for counting duplicates, finding repeated elements, and solving array and string problems.",
        "keyPoints": [
            "Map each element to its frequency.",
            "Increase the count whenever an element appears again.",
            "Hash maps provide average O(1) updates.",
            "Frequency maps are useful in array and string problems."
        ],
        "pseudocode": """CREATE empty frequency map

FOR each value in array
    frequency[value] = frequency[value] + 1

PRINT frequency map""",
        "example": {
            "input": "Array: [1, 2, 2, 3, 1, 2]",
            "output": "1: 2, 2: 3, 3: 1",
            "explanation": "The map stores the number of occurrences of each distinct value."
        },
        "implementations": {
            "Java": """import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] a = {1, 2, 2, 3, 1, 2};
        Map<Integer, Integer> frequency = new HashMap<>();

        for (int value : a) {
            frequency.put(value, frequency.getOrDefault(value, 0) + 1);
        }

        System.out.println(frequency);
    }
}""",
            "Python": """a = [1, 2, 2, 3, 1, 2]
frequency = {}

for value in a:
    frequency[value] = frequency.get(value, 0) + 1

print(frequency)""",
            "C": """#include <stdio.h>

int main(void) {
    int a[] = {1, 2, 2, 3, 1, 2};
    int frequency[4] = {0};

    for (int i = 0; i < 6; i++) {
        if (a[i] >= 1 && a[i] <= 3)
            frequency[a[i]]++;
    }

    for (int i = 1; i <= 3; i++) {
        if (frequency[i] > 0)
            printf("%d: %d\\n", i, frequency[i]);
    }
    return 0;
}"""
        },
        "complexity": {"time": "Average O(n)", "space": "O(k), where k is the number of distinct values"},
        "commonMistakes": [
            "Resetting a frequency instead of incrementing it.",
            "Assuming values are always within a small fixed range.",
            "Forgetting to handle negative values when using an array as a frequency table."
        ]
    },
    {
        "lessonId": "HASHING_06",
        "title": "Two Sum Using Hashing",
        "sequence": 6,
        "difficulty": "Medium",
        "explanation": "The Two Sum problem asks us to find two different array elements whose sum equals a target. A hash map stores previously seen values and their indexes, allowing us to check for the required complement efficiently.",
        "keyPoints": [
            "For each value, calculate target minus value.",
            "Check whether the complement already exists.",
            "Store the current value and its index after checking.",
            "This approach takes average O(n) time.",
            "Do not use the same array element twice."
        ],
        "pseudocode": """CREATE empty map

FOR each index i
    complement = target - array[i]

    IF complement exists in map
        RETURN map[complement], i

    map[array[i]] = i""",
        "example": {
            "input": "Array: [2, 7, 11, 15], Target: 9",
            "output": "[0, 1]",
            "explanation": "The elements 2 and 7 add up to 9. Their indexes are 0 and 1."
        },
        "implementations": {
            "Java": """import java.util.*;

public class Main {
    static int[] twoSum(int[] a, int target) {
        Map<Integer, Integer> map = new HashMap<>();

        for (int i = 0; i < a.length; i++) {
            int complement = target - a[i];

            if (map.containsKey(complement)) {
                return new int[]{map.get(complement), i};
            }

            map.put(a[i], i);
        }

        return new int[]{-1, -1};
    }

    public static void main(String[] args) {
        int[] result = twoSum(new int[]{2, 7, 11, 15}, 9);
        System.out.println(Arrays.toString(result));
    }
}""",
            "Python": """def two_sum(a, target):
    seen = {}

    for i, value in enumerate(a):
        complement = target - value

        if complement in seen:
            return [seen[complement], i]

        seen[value] = i

    return [-1, -1]

print(two_sum([2, 7, 11, 15], 9))""",
            "C": """#include <stdio.h>

void twoSum(int a[], int n, int target) {
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            if (a[i] + a[j] == target) {
                printf("[%d, %d]\\n", i, j);
                return;
            }
        }
    }

    printf("No pair found\\n");
}

int main(void) {
    int a[] = {2, 7, 11, 15};
    twoSum(a, 4, 9);
    return 0;
}"""
        },
        "complexity": {"time": "O(n) average using a hash map; O(n^2) in the C demonstration", "space": "O(n) for the hash map; O(1) auxiliary space in the C demonstration"},
        "commonMistakes": [
            "Checking the current value before considering previously seen elements.",
            "Using the same element twice.",
            "Returning values instead of indexes when indexes are required.",
            "Assuming the C nested-loop demonstration has the same complexity as the hash-map approach."
        ]
    }
]

data = {
    "topicId": "hashing",
    "topicName": "Hashing",
    "lessons": lessons
}

for folder in [
    Path("resources/dsa/learning-materials"),
    Path("frontend/public/data/dsa/learning-materials")
]:
    folder.mkdir(parents=True, exist_ok=True)
    output = folder / "hashing.json"
    output.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8"
    )
    print(f"Generated: {output} | Lessons: {len(lessons)}")

print("Hashing learning materials generated successfully.")
