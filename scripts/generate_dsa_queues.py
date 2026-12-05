import json
from pathlib import Path

RESOURCE = Path("resources/dsa/learning-materials")
PUBLIC = Path("frontend/public/data/dsa/learning-materials")


def lesson(lesson_id, title, sequence, difficulty, explanation,
           key_points, pseudocode, example, java, python, c,
           time_complexity, space_complexity, mistakes):
    return {
        "lessonId": lesson_id,
        "title": title,
        "sequence": sequence,
        "difficulty": difficulty,
        "explanation": explanation,
        "keyPoints": key_points,
        "pseudocode": pseudocode,
        "example": example,
        "implementations": {
            "Java": java,
            "Python": python,
            "C": c
        },
        "complexity": {
            "time": time_complexity,
            "space": space_complexity
        },
        "commonMistakes": mistakes
    }


LESSONS = [

    lesson(
        "QUEUE_01", "Queue Fundamentals", 1, "Easy",
        "A queue is a linear data structure that follows FIFO (First In, First Out). The first element inserted is the first element removed. Insertion is called enqueue and deletion is called dequeue.",
        [
            "Queue follows FIFO order.",
            "Enqueue inserts an element at the rear.",
            "Dequeue removes an element from the front.",
            "Front identifies the first element.",
            "Rear identifies the last element.",
            "Underflow occurs when removing from an empty queue."
        ],
        "Create an empty queue.\nFor enqueue, insert an element at the rear.\nFor dequeue, remove the front element if the queue is not empty.\nFor peek, return the front element without removing it.",
        "Enqueue 10, 20, 30.\nFront: 10\nRear: 30\nDequeue removes 10.\nNew front: 20",
        """import java.util.LinkedList;
import java.util.Queue;

class QueueDemo {
    public static void main(String[] args) {
        Queue<Integer> queue = new LinkedList<>();

        queue.offer(10);
        queue.offer(20);
        queue.offer(30);

        System.out.println(queue.peek());
        System.out.println(queue.poll());
        System.out.println(queue.peek());
    }
}""",
        """from collections import deque

queue = deque()

queue.append(10)
queue.append(20)
queue.append(30)

print(queue[0])
print(queue.popleft())
print(queue[0])""",
        """#include <stdio.h>

#define MAX 100

int queue[MAX];
int front = 0;
int rear = -1;

void enqueue(int value) {
    if (rear == MAX - 1) {
        printf("Queue Overflow\\n");
        return;
    }
    queue[++rear] = value;
}

int dequeue(void) {
    if (front > rear) {
        printf("Queue Underflow\\n");
        return -1;
    }
    return queue[front++];
}

int peek(void) {
    if (front > rear) return -1;
    return queue[front];
}""",
        "Enqueue and dequeue: O(1) for a suitable queue implementation",
        "O(n) for storing n elements",
        [
            "Confusing FIFO with LIFO.",
            "Removing an element from the rear instead of the front.",
            "Dequeue from an empty queue."
        ]
    ),

    lesson(
        "QUEUE_02", "Queue Implementation Using Arrays", 2, "Easy",
        "An array can implement a simple queue using front and rear indices. Enqueue inserts at the rear and dequeue removes from the front. A simple linear array queue does not reuse the freed positions at the beginning.",
        [
            "Initialize front to 0 and rear to -1.",
            "Enqueue increments rear before storing.",
            "Dequeue reads the front element and increments front.",
            "Check whether the queue is empty before dequeue.",
            "A linear array queue can waste space after repeated dequeues."
        ],
        "Initialize front = 0 and rear = -1.\nEnqueue: if rear is at capacity - 1, report overflow; otherwise increment rear and insert.\nDequeue: if front > rear, report underflow; otherwise return queue[front] and increment front.",
        "Capacity = 5\nEnqueue 10, 20, 30.\nDequeue returns 10.\nRemaining elements: 20, 30.",
        """class ArrayQueue {
    private int[] queue;
    private int front = 0;
    private int rear = -1;

    ArrayQueue(int capacity) {
        queue = new int[capacity];
    }

    void enqueue(int value) {
        if (rear == queue.length - 1) {
            throw new IllegalStateException("Queue full");
        }
        queue[++rear] = value;
    }

    int dequeue() {
        if (front > rear) {
            throw new IllegalStateException("Queue empty");
        }
        return queue[front++];
    }

    int peek() {
        if (front > rear) {
            throw new IllegalStateException("Queue empty");
        }
        return queue[front];
    }
}""",
        """class ArrayQueue:
    def __init__(self, capacity):
        self.queue = [0] * capacity
        self.front = 0
        self.rear = -1

    def enqueue(self, value):
        if self.rear == len(self.queue) - 1:
            raise OverflowError("Queue full")
        self.rear += 1
        self.queue[self.rear] = value

    def dequeue(self):
        if self.front > self.rear:
            raise IndexError("Queue empty")
        value = self.queue[self.front]
        self.front += 1
        return value

    def peek(self):
        if self.front > self.rear:
            raise IndexError("Queue empty")
        return self.queue[self.front]""",
        """#include <stdio.h>

#define MAX 100

typedef struct {
    int items[MAX];
    int front;
    int rear;
} Queue;

void initialize(Queue* q) {
    q->front = 0;
    q->rear = -1;
}

int enqueue(Queue* q, int value) {
    if (q->rear == MAX - 1) return 0;
    q->items[++q->rear] = value;
    return 1;
}

int dequeue(Queue* q, int* result) {
    if (q->front > q->rear) return 0;
    *result = q->items[q->front++];
    return 1;
}

int peek(Queue* q, int* result) {
    if (q->front > q->rear) return 0;
    *result = q->items[q->front];
    return 1;
}""",
        "Enqueue and dequeue: O(1); unused array positions are not reused",
        "O(n) for an array of capacity n",
        [
            "Forgetting to initialize front and rear.",
            "Checking only rear when testing whether the queue is empty.",
            "Assuming a linear array queue automatically reuses removed positions."
        ]
    ),

    lesson(
        "QUEUE_03", "Circular Queue", 3, "Medium",
        "A circular queue connects the last array position back to the first. It reuses empty positions created by dequeue operations. Modulo arithmetic is used to move indices around the array.",
        [
            "The next index is calculated using (index + 1) % capacity.",
            "The queue is empty when size is zero.",
            "The queue is full when size equals capacity.",
            "Enqueue updates rear circularly.",
            "Dequeue updates front circularly."
        ],
        "Initialize front = 0, rear = -1, size = 0.\nEnqueue: if size == capacity, report full; otherwise update rear circularly, insert and increment size.\nDequeue: if size == 0, report empty; otherwise read front, update front circularly and decrement size.",
        "Capacity = 3\nEnqueue 10, 20, 30.\nDequeue 10.\nEnqueue 40 at the reused position.\nQueue order: 20, 30, 40.",
        """class CircularQueue {
    private int[] data;
    private int front = 0;
    private int rear = -1;
    private int size = 0;

    CircularQueue(int capacity) {
        data = new int[capacity];
    }

    void enqueue(int value) {
        if (size == data.length) {
            throw new IllegalStateException("Queue full");
        }

        rear = (rear + 1) % data.length;
        data[rear] = value;
        size++;
    }

    int dequeue() {
        if (size == 0) {
            throw new IllegalStateException("Queue empty");
        }

        int value = data[front];
        front = (front + 1) % data.length;
        size--;
        return value;
    }

    int peek() {
        if (size == 0) {
            throw new IllegalStateException("Queue empty");
        }
        return data[front];
    }
}""",
        """class CircularQueue:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.data = [0] * capacity
        self.front = 0
        self.rear = -1
        self.size = 0

    def enqueue(self, value):
        if self.size == len(self.data):
            raise OverflowError("Queue full")

        self.rear = (self.rear + 1) % len(self.data)
        self.data[self.rear] = value
        self.size += 1

    def dequeue(self):
        if self.size == 0:
            raise IndexError("Queue empty")

        value = self.data[self.front]
        self.front = (self.front + 1) % len(self.data)
        self.size -= 1
        return value

    def peek(self):
        if self.size == 0:
            raise IndexError("Queue empty")
        return self.data[self.front]""",
        """#include <stdio.h>

#define MAX 100

typedef struct {
    int items[MAX];
    int front;
    int rear;
    int size;
} CircularQueue;

void initialize(CircularQueue* q) {
    q->front = 0;
    q->rear = -1;
    q->size = 0;
}

int enqueue(CircularQueue* q, int value) {
    if (q->size == MAX) return 0;

    q->rear = (q->rear + 1) % MAX;
    q->items[q->rear] = value;
    q->size++;
    return 1;
}

int dequeue(CircularQueue* q, int* result) {
    if (q->size == 0) return 0;

    *result = q->items[q->front];
    q->front = (q->front + 1) % MAX;
    q->size--;
    return 1;
}

int peek(CircularQueue* q, int* result) {
    if (q->size == 0) return 0;
    *result = q->items[q->front];
    return 1;
}""",
        "Enqueue and dequeue: O(1)",
        "O(n) for capacity n",
        [
            "Forgetting modulo when updating an index.",
            "Using front == rear alone to distinguish full and empty without a suitable design.",
            "Not updating size after enqueue or dequeue.",
            "Using a zero-capacity queue."
        ]
    ),

    lesson(
        "QUEUE_04", "Queue Implementation Using Linked Lists", 4, "Medium",
        "A linked-list queue uses nodes and two pointers: front and rear. New nodes are inserted at the rear and removed from the front. Both operations take constant time.",
        [
            "Front points to the first node.",
            "Rear points to the last node.",
            "Enqueue inserts after rear.",
            "Dequeue removes front.",
            "When the last node is removed, both pointers become null."
        ],
        "Enqueue: create a node.\nIf rear is null, set front and rear to the new node.\nOtherwise connect rear.next to the new node and update rear.\nDequeue: if front is null, report empty.\nSave front.data and move front to front.next.\nIf front becomes null, set rear to null.",
        "Enqueue 10, 20, 30.\nFront -> 10 -> 20 -> 30 <- Rear\nDequeue removes 10.",
        """class Node {
    int data;
    Node next;

    Node(int data) {
        this.data = data;
    }
}

class LinkedQueue {
    Node front;
    Node rear;

    void enqueue(int value) {
        Node node = new Node(value);

        if (rear == null) {
            front = rear = node;
            return;
        }

        rear.next = node;
        rear = node;
    }

    int dequeue() {
        if (front == null) {
            throw new IllegalStateException("Queue empty");
        }

        int value = front.data;
        front = front.next;

        if (front == null) {
            rear = null;
        }

        return value;
    }
}""",
        """class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, value):
        node = Node(value)

        if self.rear is None:
            self.front = self.rear = node
            return

        self.rear.next = node
        self.rear = node

    def dequeue(self):
        if self.front is None:
            raise IndexError("Queue empty")

        value = self.front.data
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return value""",
        """#include <stdlib.h>

struct Node {
    int data;
    struct Node* next;
};

typedef struct {
    struct Node* front;
    struct Node* rear;
} Queue;

void initialize(Queue* q) {
    q->front = NULL;
    q->rear = NULL;
}

int enqueue(Queue* q, int value) {
    struct Node* node = malloc(sizeof(struct Node));
    if (node == NULL) return 0;

    node->data = value;
    node->next = NULL;

    if (q->rear == NULL) {
        q->front = q->rear = node;
        return 1;
    }

    q->rear->next = node;
    q->rear = node;
    return 1;
}

int dequeue(Queue* q, int* result) {
    if (q->front == NULL) return 0;

    struct Node* temp = q->front;
    *result = temp->data;
    q->front = temp->next;

    if (q->front == NULL) {
        q->rear = NULL;
    }

    free(temp);
    return 1;
}""",
        "Enqueue and dequeue: O(1)",
        "O(n) for n nodes",
        [
            "Not updating rear when the last node is removed.",
            "Inserting at the front instead of the rear.",
            "Forgetting to free the removed node in C."
        ]
    ),

    lesson(
        "QUEUE_05", "Deque (Double-Ended Queue)", 5, "Medium",
        "A deque is a double-ended queue that supports insertion and deletion at both the front and rear. It can be used to implement both stack-like and queue-like behavior.",
        [
            "Insert at front and rear.",
            "Delete from front and rear.",
            "A deque supports more operations than a basic queue.",
            "A circular array or doubly linked list can implement a deque.",
            "In Java, ArrayDeque provides efficient deque operations."
        ],
        "Create an empty deque.\nInsertFront adds an element at the front.\nInsertRear adds an element at the rear.\nDeleteFront removes the front element.\nDeleteRear removes the rear element.",
        "InsertRear 10.\nInsertRear 20.\nInsertFront 5.\nDeque: 5, 10, 20.\nDeleteRear removes 20.",
        """import java.util.ArrayDeque;
import java.util.Deque;

class DequeDemo {
    public static void main(String[] args) {
        Deque<Integer> deque = new ArrayDeque<>();

        deque.addFirst(5);
        deque.addLast(10);
        deque.addLast(20);

        System.out.println(deque.peekFirst());
        System.out.println(deque.peekLast());

        deque.removeFirst();
        deque.removeLast();
    }
}""",
        """from collections import deque

dq = deque()

dq.appendleft(5)
dq.append(10)
dq.append(20)

print(dq[0])
print(dq[-1])

dq.popleft()
dq.pop()""",
        """#include <stdio.h>

#define MAX 100

typedef struct {
    int data[MAX];
    int front;
    int rear;
    int size;
} Deque;

void initialize(Deque* d) {
    d->front = 0;
    d->rear = -1;
    d->size = 0;
}

int insertFront(Deque* d, int value) {
    if (d->size == MAX) return 0;

    d->front = (d->front - 1 + MAX) % MAX;
    d->data[d->front] = value;

    if (d->size == 0) d->rear = d->front;

    d->size++;
    return 1;
}

int insertRear(Deque* d, int value) {
    if (d->size == MAX) return 0;

    d->rear = (d->rear + 1) % MAX;
    d->data[d->rear] = value;

    if (d->size == 0) d->front = d->rear;

    d->size++;
    return 1;
}

int deleteFront(Deque* d, int* result) {
    if (d->size == 0) return 0;

    *result = d->data[d->front];
    d->front = (d->front + 1) % MAX;
    d->size--;

    if (d->size == 0) {
        d->front = 0;
        d->rear = -1;
    }

    return 1;
}

int deleteRear(Deque* d, int* result) {
    if (d->size == 0) return 0;

    *result = d->data[d->rear];
    d->rear = (d->rear - 1 + MAX) % MAX;
    d->size--;

    if (d->size == 0) {
        d->front = 0;
        d->rear = -1;
    }

    return 1;
}""",
        "Insertion and deletion at either end: O(1)",
        "O(n) for capacity n",
        [
            "Confusing front and rear operations.",
            "Forgetting circular index updates.",
            "Not handling the transition between empty and non-empty states."
        ]
    ),

    lesson(
        "QUEUE_06", "Priority Queue", 6, "Medium",
        "A priority queue removes elements according to priority rather than insertion order. A heap is commonly used to implement it efficiently.",
        [
            "Each element has an associated priority or ordering value.",
            "The highest-priority element is removed first.",
            "A min-heap removes the smallest value first.",
            "A max-heap removes the largest value first.",
            "Heap insertion and removal take O(log n)."
        ],
        "Create a priority queue.\nInsert elements with their priorities.\nRemove the element at the highest priority.\nRepeat until the queue is empty.",
        "Min-priority queue:\nInsert 30, 10, 20.\nRemoval order: 10, 20, 30.",
        """import java.util.PriorityQueue;

class PriorityQueueDemo {
    public static void main(String[] args) {
        PriorityQueue<Integer> pq = new PriorityQueue<>();

        pq.offer(30);
        pq.offer(10);
        pq.offer(20);

        while (!pq.isEmpty()) {
            System.out.println(pq.poll());
        }
    }
}""",
        """import heapq

pq = []

heapq.heappush(pq, 30)
heapq.heappush(pq, 10)
heapq.heappush(pq, 20)

while pq:
    print(heapq.heappop(pq))""",
        """#include <stdio.h>

#define MAX 100

typedef struct {
    int data[MAX];
    int size;
} MinPriorityQueue;

void initialize(MinPriorityQueue* pq) {
    pq->size = 0;
}

int insert(MinPriorityQueue* pq, int value) {
    if (pq->size == MAX) return 0;

    int i = pq->size++;

    while (i > 0) {
        int parent = (i - 1) / 2;

        if (pq->data[parent] <= value) break;

        pq->data[i] = pq->data[parent];
        i = parent;
    }

    pq->data[i] = value;
    return 1;
}

int removeMin(MinPriorityQueue* pq, int* result) {
    if (pq->size == 0) return 0;

    *result = pq->data[0];
    int last = pq->data[--pq->size];

    if (pq->size == 0) return 1;

    int i = 0;

    while (2 * i + 1 < pq->size) {
        int child = 2 * i + 1;

        if (child + 1 < pq->size &&
            pq->data[child + 1] < pq->data[child]) {
            child++;
        }

        if (last <= pq->data[child]) break;

        pq->data[i] = pq->data[child];
        i = child;
    }

    pq->data[i] = last;
    return 1;
}""",
        "Insert and remove: O(log n); peek: O(1)",
        "O(n) for storing n elements",
        [
            "Assuming a priority queue always follows FIFO.",
            "Confusing min-heap and max-heap ordering.",
            "Assuming all priority queue implementations use the same ordering.",
            "Not handling an empty priority queue."
        ]
    )
]


def main():
    RESOURCE.mkdir(parents=True, exist_ok=True)
    PUBLIC.mkdir(parents=True, exist_ok=True)

    payload = {
        "topicId": "DSA_QUEUES",
        "topicSlug": "queues",
        "topicName": "Queues",
        "lessons": LESSONS
    }

    for folder in (RESOURCE, PUBLIC):
        path = folder / "queues.json"
        path.write_text(
            json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8"
        )
        print(f"Created: {path}")

    print("\nQUEUES BATCH COMPLETED")
    print("Total lessons:", len(LESSONS))
    print("Languages: Java, Python, C")


if __name__ == "__main__":
    if len(LESSONS) != 6:
        raise ValueError(f"Expected 6 lessons, found {len(LESSONS)}")
    main()
