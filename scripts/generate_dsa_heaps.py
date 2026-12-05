
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUTS = [
    ROOT / "resources/dsa/learning-materials/heaps.json",
    ROOT / "frontend/public/data/dsa/learning-materials/heaps.json",
]


def make_lesson(sequence, title, difficulty, explanation, key_points,
                pseudocode, example, java, python, c,
                time_complexity, space_complexity, mistakes):
    return {
        "lessonId": f"HEAPS_{sequence:03}",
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
        "Heap Fundamentals and Properties",
        "Easy",
        "A heap is a complete binary tree that follows a specific ordering rule. "
        "In a max heap, every parent is greater than or equal to its children. "
        "In a min heap, every parent is smaller than or equal to its children. "
        "Heaps are commonly stored in arrays.",
        [
            "A heap is a complete binary tree.",
            "Max heap: parent is greater than or equal to its children.",
            "Min heap: parent is smaller than or equal to its children.",
            "For a zero-based array, parent of i is (i - 1) // 2.",
            "Left child is 2 * i + 1 and right child is 2 * i + 2."
        ],
        "For a node at index i:\n"
        "Parent = (i - 1) / 2\n"
        "Left child = 2 * i + 1\n"
        "Right child = 2 * i + 2",
        "For array [50, 30, 40, 10, 20], the node at index 1 is 30. "
        "Its parent is at index 0 and its children are at indices 3 and 4.",
        """public class Main {
    public static void main(String[] args) {
        int i = 1;
        System.out.println("Parent: " + ((i - 1) / 2));
        System.out.println("Left child: " + (2 * i + 1));
        System.out.println("Right child: " + (2 * i + 2));
    }
}""",
        """i = 1
print("Parent:", (i - 1) // 2)
print("Left child:", 2 * i + 1)
print("Right child:", 2 * i + 2)""",
        """#include <stdio.h>

int main(void) {
    int i = 1;
    printf("Parent: %d\\n", (i - 1) / 2);
    printf("Left child: %d\\n", 2 * i + 1);
    printf("Right child: %d\\n", 2 * i + 2);
    return 0;
}""",
        "O(1) for calculating parent and child indices.",
        "O(1) auxiliary space.",
        [
            "Using one-based indexing formulas with a zero-based array.",
            "Assuming a heap is always a fully filled binary tree.",
            "Confusing heap ordering with a fully sorted array."
        ]
    ),

    make_lesson(
        2,
        "Min Heap and Max Heap",
        "Easy",
        "A min heap keeps the smallest value at the root. A max heap keeps "
        "the largest value at the root. Both maintain the complete binary "
        "tree structure and their ordering property.",
        [
            "The root of a min heap is the minimum element.",
            "The root of a max heap is the maximum element.",
            "Siblings do not need to be sorted.",
            "A heap is not the same as a sorted array."
        ],
        "To check a max heap:\n"
        "For every parent, compare it with its existing children.\n"
        "If a parent is smaller than a child, the max heap property is violated.",
        "Array [50, 30, 40, 10, 20] is a max heap because each parent "
        "is greater than its children.",
        """public class Main {
    static boolean isMaxHeap(int[] a) {
        for (int i = 0; i < a.length / 2; i++) {
            int left = 2 * i + 1;
            int right = 2 * i + 2;

            if (left < a.length && a[i] < a[left])
                return false;

            if (right < a.length && a[i] < a[right])
                return false;
        }
        return true;
    }

    public static void main(String[] args) {
        int[] a = {50, 30, 40, 10, 20};
        System.out.println(isMaxHeap(a));
    }
}""",
        """def is_max_heap(a):
    for i in range(len(a) // 2):
        left = 2 * i + 1
        right = 2 * i + 2

        if left < len(a) and a[i] < a[left]:
            return False
        if right < len(a) and a[i] < a[right]:
            return False

    return True


a = [50, 30, 40, 10, 20]
print(is_max_heap(a))""",
        """#include <stdio.h>
#include <stdbool.h>

bool isMaxHeap(int a[], int n) {
    for (int i = 0; i < n / 2; i++) {
        int left = 2 * i + 1;
        int right = 2 * i + 2;

        if (left < n && a[i] < a[left])
            return false;

        if (right < n && a[i] < a[right])
            return false;
    }
    return true;
}

int main(void) {
    int a[] = {50, 30, 40, 10, 20};
    int n = sizeof(a) / sizeof(a[0]);

    printf("%s\\n", isMaxHeap(a, n) ? "Max Heap" : "Not a Max Heap");
    return 0;
}""",
        "O(n) to check all parent-child relationships.",
        "O(1) auxiliary space.",
        [
            "Checking only the root instead of every parent.",
            "Assuming the left child must be greater than the right child.",
            "Thinking every level must be sorted."
        ]
    ),

    make_lesson(
        3,
        "Heapify and Building a Heap",
        "Medium",
        "Heapify is the process of restoring the heap property at a node. "
        "For a max heap, the parent is compared with its children and swapped "
        "with the largest child when necessary. Building a heap applies "
        "heapify from the last non-leaf node up to the root.",
        [
            "Leaf nodes already satisfy the heap property.",
            "The last non-leaf node is at index n / 2 - 1.",
            "Heapify moves an element down the tree.",
            "Building a heap takes O(n) time."
        ],
        "Start at the last non-leaf node.\n"
        "Compare the node with its children.\n"
        "Swap with the largest child if needed.\n"
        "Continue heapifying the affected subtree.\n"
        "Move towards the root.",
        "For [10, 30, 20, 5, 15], heapifying from the bottom "
        "can produce a valid max heap [30, 15, 20, 5, 10].",
        """public class Main {
    static void heapify(int[] a, int n, int i) {
        int largest = i;
        int left = 2 * i + 1;
        int right = 2 * i + 2;

        if (left < n && a[left] > a[largest])
            largest = left;

        if (right < n && a[right] > a[largest])
            largest = right;

        if (largest != i) {
            int temp = a[i];
            a[i] = a[largest];
            a[largest] = temp;
            heapify(a, n, largest);
        }
    }

    static void buildHeap(int[] a) {
        for (int i = a.length / 2 - 1; i >= 0; i--)
            heapify(a, a.length, i);
    }

    public static void main(String[] args) {
        int[] a = {10, 30, 20, 5, 15};
        buildHeap(a);
        for (int x : a) System.out.print(x + " ");
    }
}""",
        """def heapify(a, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and a[left] > a[largest]:
        largest = left
    if right < n and a[right] > a[largest]:
        largest = right

    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        heapify(a, n, largest)


def build_heap(a):
    for i in range(len(a) // 2 - 1, -1, -1):
        heapify(a, len(a), i)


a = [10, 30, 20, 5, 15]
build_heap(a)
print(a)""",
        """#include <stdio.h>

void heapify(int a[], int n, int i) {
    int largest = i;
    int left = 2 * i + 1;
    int right = 2 * i + 2;

    if (left < n && a[left] > a[largest])
        largest = left;
    if (right < n && a[right] > a[largest])
        largest = right;

    if (largest != i) {
        int temp = a[i];
        a[i] = a[largest];
        a[largest] = temp;
        heapify(a, n, largest);
    }
}

void buildHeap(int a[], int n) {
    for (int i = n / 2 - 1; i >= 0; i--)
        heapify(a, n, i);
}

int main(void) {
    int a[] = {10, 30, 20, 5, 15};
    int n = sizeof(a) / sizeof(a[0]);

    buildHeap(a, n);

    for (int i = 0; i < n; i++)
        printf("%d ", a[i]);

    return 0;
}""",
        "O(n) to build a heap; O(log n) for one heapify operation.",
        "O(log n) recursion stack for heapify.",
        [
            "Starting heap construction from the root.",
            "Forgetting to continue heapifying after a swap.",
            "Claiming building a heap takes O(n log n) in the bottom-up method."
        ]
    ),

    make_lesson(
        4,
        "Insertion into a Binary Heap",
        "Medium",
        "To insert into a max heap, place the new value at the end of the "
        "array and move it upwards while it is greater than its parent. "
        "This process is called sift-up or bubble-up.",
        [
            "Insert the value at the next available position.",
            "Compare it with its parent.",
            "Swap while the heap property is violated.",
            "Insertion takes O(log n) time."
        ],
        "Add the new value at the end.\n"
        "While it is not the root and it is greater than its parent:\n"
        "Swap it with its parent.\n"
        "Stop when the max heap property is restored.",
        "Insert 45 into max heap [50, 30, 40, 10, 20]. "
        "The value is added at the end and remains there because "
        "its parent is 40, which is smaller? It swaps with 40, "
        "then stops below 50. Result: [50, 30, 45, 10, 20, 40].",
        """import java.util.ArrayList;

public class Main {
    static void insert(ArrayList<Integer> heap, int value) {
        heap.add(value);
        int i = heap.size() - 1;

        while (i > 0) {
            int parent = (i - 1) / 2;
            if (heap.get(parent) >= heap.get(i))
                break;

            int temp = heap.get(parent);
            heap.set(parent, heap.get(i));
            heap.set(i, temp);
            i = parent;
        }
    }

    public static void main(String[] args) {
        ArrayList<Integer> heap =
            new ArrayList<>(java.util.Arrays.asList(50, 30, 40, 10, 20));

        insert(heap, 45);
        System.out.println(heap);
    }
}""",
        """def insert(heap, value):
    heap.append(value)
    i = len(heap) - 1

    while i > 0:
        parent = (i - 1) // 2
        if heap[parent] >= heap[i]:
            break

        heap[parent], heap[i] = heap[i], heap[parent]
        i = parent


heap = [50, 30, 40, 10, 20]
insert(heap, 45)
print(heap)""",
        """#include <stdio.h>

void insert(int heap[], int *n, int value) {
    int i = (*n)++;
    heap[i] = value;

    while (i > 0) {
        int parent = (i - 1) / 2;

        if (heap[parent] >= heap[i])
            break;

        int temp = heap[parent];
        heap[parent] = heap[i];
        heap[i] = temp;

        i = parent;
    }
}

int main(void) {
    int heap[100] = {50, 30, 40, 10, 20};
    int n = 5;

    insert(heap, &n, 45);

    for (int i = 0; i < n; i++)
        printf("%d ", heap[i]);

    return 0;
}""",
        "O(log n) per insertion.",
        "O(1) auxiliary space for iterative insertion.",
        [
            "Inserting at the root instead of at the end.",
            "Comparing with a child instead of the parent.",
            "Forgetting to update the current index after swapping.",
            "Exceeding the fixed C array capacity."
        ]
    ),

    make_lesson(
        5,
        "Deletion and Extract Root",
        "Medium",
        "In a max heap, extracting the root removes the maximum value. "
        "Replace the root with the last element, reduce the heap size, "
        "and heapify down from the root to restore the max heap property.",
        [
            "The root contains the maximum value in a max heap.",
            "Move the last element to the root.",
            "Reduce the heap size.",
            "Heapify down using the larger child.",
            "Extraction takes O(log n) time."
        ],
        "Save the root value.\n"
        "Move the last element to the root.\n"
        "Decrease the heap size.\n"
        "Heapify down from index 0.\n"
        "Return the saved root.",
        "For max heap [50, 30, 40, 10, 20], extracting the root "
        "removes 50. The last value moves to the root and heapify "
        "restores the heap: [40, 30, 20, 10].",
        """public class Main {
    static void heapify(int[] a, int n, int i) {
        int largest = i;
        int left = 2 * i + 1;
        int right = 2 * i + 2;

        if (left < n && a[left] > a[largest])
            largest = left;
        if (right < n && a[right] > a[largest])
            largest = right;

        if (largest != i) {
            int temp = a[i];
            a[i] = a[largest];
            a[largest] = temp;
            heapify(a, n, largest);
        }
    }

    static int extractMax(int[] a, int n) {
        if (n <= 0) throw new IllegalStateException("Heap is empty");

        int result = a[0];
        a[0] = a[n - 1];
        heapify(a, n - 1, 0);
        return result;
    }

    public static void main(String[] args) {
        int[] heap = {50, 30, 40, 10, 20};
        System.out.println(extractMax(heap, heap.length));
    }
}""",
        """def heapify(a, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and a[left] > a[largest]:
        largest = left
    if right < n and a[right] > a[largest]:
        largest = right

    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        heapify(a, n, largest)


def extract_max(heap):
    if not heap:
        raise IndexError("Heap is empty")

    result = heap[0]
    last = heap.pop()

    if heap:
        heap[0] = last
        heapify(heap, len(heap), 0)

    return result


heap = [50, 30, 40, 10, 20]
print(extract_max(heap))
print(heap)""",
        """#include <stdio.h>
#include <stdbool.h>

void heapify(int a[], int n, int i) {
    int largest = i;
    int left = 2 * i + 1;
    int right = 2 * i + 2;

    if (left < n && a[left] > a[largest])
        largest = left;
    if (right < n && a[right] > a[largest])
        largest = right;

    if (largest != i) {
        int temp = a[i];
        a[i] = a[largest];
        a[largest] = temp;
        heapify(a, n, largest);
    }
}

int extractMax(int a[], int *n) {
    if (*n <= 0) return -1;

    int result = a[0];
    a[0] = a[*n - 1];
    (*n)--;

    if (*n > 0)
        heapify(a, *n, 0);

    return result;
}

int main(void) {
    int heap[] = {50, 30, 40, 10, 20};
    int n = 5;

    printf("Extracted: %d\\n", extractMax(heap, &n));

    for (int i = 0; i < n; i++)
        printf("%d ", heap[i]);

    return 0;
}""",
        "O(log n) per extraction.",
        "O(log n) recursion stack for heapify.",
        [
            "Removing the root without moving the last element.",
            "Heapifying before reducing the heap size.",
            "Using the smaller child when restoring a max heap.",
            "Extracting from an empty heap without checking."
        ]
    ),

    make_lesson(
        6,
        "Heap Sort",
        "Medium",
        "Heap sort uses a max heap to sort an array in ascending order. "
        "First build a max heap. Then repeatedly swap the root with the "
        "last element in the active heap, reduce the heap size, and "
        "heapify the root.",
        [
            "Build a max heap from the input array.",
            "The largest value is at the root.",
            "Swap the root with the last active element.",
            "Reduce the active heap size and heapify.",
            "Heap sort takes O(n log n) time.",
            "Heap sort sorts in place and is not stable."
        ],
        "Build a max heap.\n"
        "For end from n - 1 down to 1:\n"
        "Swap the root with the element at end.\n"
        "Heapify the reduced heap.\n"
        "The array becomes sorted in ascending order.",
        "Input [4, 10, 3, 5, 1] becomes [1, 3, 4, 5, 10] "
        "after heap sort.",
        """public class Main {
    static void heapify(int[] a, int n, int i) {
        int largest = i;
        int left = 2 * i + 1;
        int right = 2 * i + 2;

        if (left < n && a[left] > a[largest])
            largest = left;
        if (right < n && a[right] > a[largest])
            largest = right;

        if (largest != i) {
            int temp = a[i];
            a[i] = a[largest];
            a[largest] = temp;
            heapify(a, n, largest);
        }
    }

    static void heapSort(int[] a) {
        int n = a.length;

        for (int i = n / 2 - 1; i >= 0; i--)
            heapify(a, n, i);

        for (int end = n - 1; end > 0; end--) {
            int temp = a[0];
            a[0] = a[end];
            a[end] = temp;
            heapify(a, end, 0);
        }
    }

    public static void main(String[] args) {
        int[] a = {4, 10, 3, 5, 1};
        heapSort(a);
        for (int x : a) System.out.print(x + " ");
    }
}""",
        """def heapify(a, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and a[left] > a[largest]:
        largest = left
    if right < n and a[right] > a[largest]:
        largest = right

    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        heapify(a, n, largest)


def heap_sort(a):
    n = len(a)

    for i in range(n // 2 - 1, -1, -1):
        heapify(a, n, i)

    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        heapify(a, end, 0)


a = [4, 10, 3, 5, 1]
heap_sort(a)
print(a)""",
        """#include <stdio.h>

void heapify(int a[], int n, int i) {
    int largest = i;
    int left = 2 * i + 1;
    int right = 2 * i + 2;

    if (left < n && a[left] > a[largest])
        largest = left;
    if (right < n && a[right] > a[largest])
        largest = right;

    if (largest != i) {
        int temp = a[i];
        a[i] = a[largest];
        a[largest] = temp;
        heapify(a, n, largest);
    }
}

void heapSort(int a[], int n) {
    for (int i = n / 2 - 1; i >= 0; i--)
        heapify(a, n, i);

    for (int end = n - 1; end > 0; end--) {
        int temp = a[0];
        a[0] = a[end];
        a[end] = temp;
        heapify(a, end, 0);
    }
}

int main(void) {
    int a[] = {4, 10, 3, 5, 1};
    int n = sizeof(a) / sizeof(a[0]);

    heapSort(a, n);

    for (int i = 0; i < n; i++)
        printf("%d ", a[i]);

    return 0;
}""",
        "O(n log n) in best, average, and worst cases.",
        "O(log n) recursion stack for heapify; sorting is in place.",
        [
            "Forgetting to reduce the active heap size after each swap.",
            "Using the wrong child when heapifying.",
            "Confusing ascending and descending heap sort.",
            "Assuming heap sort is stable."
        ]
    )
]


data = {
    "topicId": "DSA_HEAPS",
    "topicSlug": "heaps",
    "topicName": "Heaps",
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
print("HEAPS LEARNING MATERIALS GENERATED")
