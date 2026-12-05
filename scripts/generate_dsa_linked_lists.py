import json
from pathlib import Path

RESOURCE = Path("resources/dsa/learning-materials")
PUBLIC = Path("frontend/public/data/dsa/learning-materials")


def make_lesson(
    lesson_id, title, sequence, difficulty, explanation,
    key_points, pseudocode, example, java, python, c,
    time_complexity, space_complexity, mistakes
):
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

    make_lesson(
        "LL_01", "Linked List Fundamentals", 1, "Easy",
        "A linked list is a linear data structure made of nodes. Each node stores data and a reference to the next node. Unlike arrays, linked-list elements are not stored in consecutive memory locations.",
        [
            "A node contains data and a next reference.",
            "The head points to the first node.",
            "The last node points to null or NULL.",
            "Accessing an element by position requires traversal.",
            "Insertion and deletion can be efficient when the position is already known."
        ],
        "Create a head node.\nCreate additional nodes.\nConnect each node to the next node.\nStart at head and visit nodes until null.",
        "For values 10, 20 and 30:\n10 -> 20 -> 30 -> NULL",
        """class Node {
    int data;
    Node next;

    Node(int data) {
        this.data = data;
    }
}

class LinkedList {
    Node head;

    void display() {
        Node current = head;
        while (current != null) {
            System.out.print(current.data + " -> ");
            current = current.next;
        }
        System.out.println("NULL");
    }
}""",
        """class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")""",
        """#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node* next;
};

void display(struct Node* head) {
    struct Node* current = head;

    while (current != NULL) {
        printf("%d -> ", current->data);
        current = current->next;
    }

    printf("NULL\\n");
}""",
        "O(n) to traverse all nodes",
        "O(1) auxiliary space for traversal",
        [
            "Forgetting to initialize the next pointer.",
            "Trying to access a node after reaching NULL.",
            "Assuming linked-list elements support direct indexing."
        ]
    ),

    make_lesson(
        "LL_02", "Insertion Operations", 2, "Easy",
        "Insertion adds a new node to a linked list. A node can be inserted at the beginning, at the end, or after a particular node.",
        [
            "Beginning insertion updates the head.",
            "End insertion traverses to the last node.",
            "Insertion after a known node changes two links.",
            "Always connect the new node before losing the remaining list."
        ],
        "For beginning insertion:\nCreate a new node.\nSet newNode.next = head.\nSet head = newNode.\n\nFor end insertion:\nTraverse to the last node.\nSet last.next = newNode.",
        "Original: 10 -> 20 -> NULL\nInsert 5 at beginning:\n5 -> 10 -> 20 -> NULL",
        """class Node {
    int data;
    Node next;

    Node(int data) {
        this.data = data;
    }
}

class LinkedList {
    Node head;

    void insertBeginning(int value) {
        Node newNode = new Node(value);
        newNode.next = head;
        head = newNode;
    }

    void insertEnd(int value) {
        Node newNode = new Node(value);

        if (head == null) {
            head = newNode;
            return;
        }

        Node current = head;
        while (current.next != null) {
            current = current.next;
        }

        current.next = newNode;
    }
}""",
        """class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_beginning(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def insert_end(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node""",
        """#include <stdlib.h>

struct Node {
    int data;
    struct Node* next;
};

void insertBeginning(struct Node** head, int value) {
    struct Node* newNode = malloc(sizeof(struct Node));
    if (newNode == NULL) return;

    newNode->data = value;
    newNode->next = *head;
    *head = newNode;
}

void insertEnd(struct Node** head, int value) {
    struct Node* newNode = malloc(sizeof(struct Node));
    if (newNode == NULL) return;

    newNode->data = value;
    newNode->next = NULL;

    if (*head == NULL) {
        *head = newNode;
        return;
    }

    struct Node* current = *head;
    while (current->next != NULL) {
        current = current->next;
    }

    current->next = newNode;
}""",
        "Beginning: O(1); End: O(n) without a tail pointer",
        "O(1) auxiliary space per insertion",
        [
            "Forgetting to update head during beginning insertion.",
            "Overwriting the next pointer before connecting the new node.",
            "Not handling an empty list."
        ]
    ),

    make_lesson(
        "LL_03", "Deletion Operations", 3, "Easy",
        "Deletion removes a node from a linked list. The links must be updated so that the remaining nodes stay connected.",
        [
            "Deleting the first node requires updating head.",
            "Deleting a later node requires finding its previous node.",
            "Always handle an empty list.",
            "Check whether the target value exists before deleting."
        ],
        "If the list is empty, stop.\nIf the head contains the target, move head to head.next.\nOtherwise find the previous node.\nConnect previous.next to the target node's next.",
        "Original: 10 -> 20 -> 30 -> NULL\nDelete 20:\n10 -> 30 -> NULL",
        """class Node {
    int data;
    Node next;

    Node(int data) {
        this.data = data;
    }
}

class LinkedList {
    Node head;

    void deleteValue(int value) {
        if (head == null) return;

        if (head.data == value) {
            head = head.next;
            return;
        }

        Node current = head;

        while (current.next != null &&
               current.next.data != value) {
            current = current.next;
        }

        if (current.next != null) {
            current.next = current.next.next;
        }
    }
}""",
        """class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def delete_value(self, value):
        if self.head is None:
            return

        if self.head.data == value:
            self.head = self.head.next
            return

        current = self.head

        while current.next and current.next.data != value:
            current = current.next

        if current.next:
            current.next = current.next.next""",
        """#include <stdlib.h>

struct Node {
    int data;
    struct Node* next;
};

void deleteValue(struct Node** head, int value) {
    if (*head == NULL) return;

    struct Node* current = *head;

    if (current->data == value) {
        *head = current->next;
        free(current);
        return;
    }

    while (current->next != NULL &&
           current->next->data != value) {
        current = current->next;
    }

    if (current->next != NULL) {
        struct Node* temp = current->next;
        current->next = temp->next;
        free(temp);
    }
}""",
        "O(n) to find the node",
        "O(1) auxiliary space",
        [
            "Not handling deletion of the head node.",
            "Accessing current.next without checking for NULL.",
            "Forgetting to free deleted memory in C."
        ]
    ),

    make_lesson(
        "LL_04", "Reversing a Linked List", 4, "Medium",
        "Reversing a linked list changes the direction of all next pointers so that the last node becomes the new head.",
        [
            "Use previous, current and next pointers.",
            "Save the next node before changing a link.",
            "Reverse one link at a time.",
            "The final previous pointer becomes the new head."
        ],
        "Set previous = null.\nSet current = head.\nWhile current is not null:\n    Save current.next in nextNode.\n    Set current.next = previous.\n    Move previous to current.\n    Move current to nextNode.\nSet head = previous.",
        "Original: 10 -> 20 -> 30 -> NULL\nReversed: 30 -> 20 -> 10 -> NULL",
        """class Node {
    int data;
    Node next;

    Node(int data) {
        this.data = data;
    }
}

class LinkedList {
    Node head;

    void reverse() {
        Node previous = null;
        Node current = head;

        while (current != null) {
            Node nextNode = current.next;
            current.next = previous;
            previous = current;
            current = nextNode;
        }

        head = previous;
    }
}""",
        """class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def reverse(head):
    previous = None
    current = head

    while current:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node

    return previous""",
        """struct Node {
    int data;
    struct Node* next;
};

struct Node* reverse(struct Node* head) {
    struct Node* previous = NULL;
    struct Node* current = head;

    while (current != NULL) {
        struct Node* nextNode = current->next;
        current->next = previous;
        previous = current;
        current = nextNode;
    }

    return previous;
}""",
        "O(n) to visit every node",
        "O(1) auxiliary space",
        [
            "Changing current.next before saving the original next node.",
            "Forgetting to update the head.",
            "Using an incorrect loop condition."
        ]
    ),

    make_lesson(
        "LL_05", "Finding the Middle Node", 5, "Medium",
        "The slow and fast pointer technique finds the middle node efficiently. The slow pointer moves one step while the fast pointer moves two steps.",
        [
            "Both pointers start at the head.",
            "Slow moves one node at a time.",
            "Fast moves two nodes at a time.",
            "When fast reaches the end, slow is at the middle.",
            "For an even number of nodes, this implementation returns the second middle."
        ],
        "Set slow = head and fast = head.\nWhile fast is not null and fast.next is not null:\n    Move slow by one node.\n    Move fast by two nodes.\nReturn slow.",
        "List: 10 -> 20 -> 30 -> 40 -> 50\nMiddle node: 30",
        """class Node {
    int data;
    Node next;

    Node(int data) {
        this.data = data;
    }
}

class LinkedList {
    Node head;

    Node findMiddle() {
        Node slow = head;
        Node fast = head;

        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }

        return slow;
    }
}""",
        """class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def find_middle(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    return slow""",
        """struct Node {
    int data;
    struct Node* next;
};

struct Node* findMiddle(struct Node* head) {
    struct Node* slow = head;
    struct Node* fast = head;

    while (fast != NULL && fast->next != NULL) {
        slow = slow->next;
        fast = fast->next->next;
    }

    return slow;
}""",
        "O(n) to find the middle",
        "O(1) auxiliary space",
        [
            "Not checking fast.next before accessing fast.next.next.",
            "Moving both pointers at the same speed.",
            "Not deciding which middle to return for an even-length list."
        ]
    ),

    make_lesson(
        "LL_06", "Detecting and Removing a Loop", 6, "Medium",
        "A loop exists when a node points back to an earlier node instead of ending with NULL. Floyd's cycle detection algorithm uses slow and fast pointers to detect a loop.",
        [
            "Slow moves one step and fast moves two steps.",
            "If they meet, a cycle exists.",
            "If fast reaches NULL, no cycle exists.",
            "To remove a cycle, find its starting node and set the previous node's next pointer to NULL."
        ],
        "Set slow and fast to head.\nMove slow by one and fast by two while possible.\nIf they meet, a cycle exists.\nReset one pointer to head and move both one step at a time to find the cycle start.\nFind the node whose next points to the cycle start.\nSet that next pointer to null.",
        "For a list where 10 -> 20 -> 30 -> 40 and 40 points back to 20:\nA loop exists starting at node 20.\nAfter removal: 10 -> 20 -> 30 -> 40 -> NULL",
        """class Node {
    int data;
    Node next;

    Node(int data) {
        this.data = data;
    }
}

class LinkedList {
    Node head;

    boolean removeLoop() {
        Node slow = head;
        Node fast = head;

        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;

            if (slow == fast) {
                break;
            }
        }

        if (fast == null || fast.next == null) {
            return false;
        }

        slow = head;

        if (slow == fast) {
            while (fast.next != slow) {
                fast = fast.next;
            }
        } else {
            while (slow != fast) {
                slow = slow.next;
                fast = fast.next;
            }

            while (fast.next != slow) {
                fast = fast.next;
            }
        }

        fast.next = null;
        return true;
    }
}""",
        """class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def remove_loop(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow is fast:
            break
    else:
        return False

    slow = head

    if slow is fast:
        while fast.next is not slow:
            fast = fast.next
    else:
        while slow is not fast:
            slow = slow.next
            fast = fast.next

        while fast.next is not slow:
            fast = fast.next

    fast.next = None
    return True""",
        """struct Node {
    int data;
    struct Node* next;
};

int removeLoop(struct Node* head) {
    struct Node* slow = head;
    struct Node* fast = head;

    while (fast != NULL && fast->next != NULL) {
        slow = slow->next;
        fast = fast->next->next;

        if (slow == fast) {
            break;
        }
    }

    if (fast == NULL || fast->next == NULL) {
        return 0;
    }

    slow = head;

    if (slow == fast) {
        while (fast->next != slow) {
            fast = fast->next;
        }
    } else {
        while (slow != fast) {
            slow = slow->next;
            fast = fast->next;
        }

        while (fast->next != slow) {
            fast = fast->next;
        }
    }

    fast->next = NULL;
    return 1;
}""",
        "O(n) for cycle detection and removal",
        "O(1) auxiliary space",
        [
            "Using fast.next.next without checking fast.next.",
            "Assuming every list contains a cycle.",
            "Not handling a cycle that starts at the head.",
            "Forgetting to break the link that creates the cycle."
        ]
    )
]


def main():
    RESOURCE.mkdir(parents=True, exist_ok=True)
    PUBLIC.mkdir(parents=True, exist_ok=True)

    payload = {
        "topicId": "DSA_LINKED_LISTS",
        "topicSlug": "linked-lists",
        "topicName": "Linked Lists",
        "lessons": LESSONS
    }

    for folder in (RESOURCE, PUBLIC):
        path = folder / "linked-lists.json"
        path.write_text(
            json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8"
        )
        print(f"Created: {path}")

    print("\nLINKED LISTS BATCH COMPLETED")
    print("Total lessons:", len(LESSONS))
    print("Languages: Java, Python, C")


if __name__ == "__main__":
    if len(LESSONS) != 6:
        raise ValueError(f"Expected 6 lessons, found {len(LESSONS)}")
    main()
