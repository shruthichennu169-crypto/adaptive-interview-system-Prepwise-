import json
from pathlib import Path

lessons = [
    {
        "lessonId": "TREES_01",
        "title": "Tree Fundamentals and Terminology",
        "sequence": 1,
        "difficulty": "Easy",
        "explanation": "A tree is a non-linear hierarchical data structure made of nodes connected by edges. The topmost node is called the root. Nodes without children are leaves. A binary tree is a tree in which each node has at most two children.",
        "keyPoints": [
            "Root is the first node of a tree.",
            "A parent has one or more child nodes.",
            "A leaf node has no children.",
            "The height of a node is the longest path from that node to a leaf, measured in edges.",
            "A binary tree allows at most two children per node."
        ],
        "pseudocode": """CREATE a Node
    STORE data
    STORE left child
    STORE right child

CREATE root node
CONNECT child nodes""",
        "example": {
            "input": "Root = 1, left child = 2, right child = 3",
            "output": "1 is the root; 2 and 3 are leaf nodes",
            "explanation": "The tree contains one root and two children."
        },
        "implementations": {
            "Java": """class Node {
    int data;
    Node left, right;

    Node(int data) {
        this.data = data;
    }
}

public class Main {
    public static void main(String[] args) {
        Node root = new Node(1);
        root.left = new Node(2);
        root.right = new Node(3);

        System.out.println(root.data);
        System.out.println(root.left.data);
        System.out.println(root.right.data);
    }
}""",
            "Python": """class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

root = Node(1)
root.left = Node(2)
root.right = Node(3)

print(root.data)
print(root.left.data)
print(root.right.data)""",
            "C": """#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node *left;
    struct Node *right;
};

struct Node *createNode(int data) {
    struct Node *node = malloc(sizeof(struct Node));
    if (node == NULL) return NULL;

    node->data = data;
    node->left = NULL;
    node->right = NULL;
    return node;
}

int main(void) {
    struct Node *root = createNode(1);
    if (root == NULL) return 1;

    root->left = createNode(2);
    root->right = createNode(3);

    printf("%d %d %d\\n",
           root->data, root->left->data, root->right->data);

    free(root->left);
    free(root->right);
    free(root);
    return 0;
}"""
        },
        "complexity": {"time": "O(1) to create one node", "space": "O(n) for n nodes"},
        "commonMistakes": [
            "Confusing a tree with a linear data structure.",
            "Assuming every tree node must have two children.",
            "Confusing the depth of a node with the height of a node."
        ]
    },
    {
        "lessonId": "TREES_02",
        "title": "Binary Tree Traversals: Inorder, Preorder and Postorder",
        "sequence": 2,
        "difficulty": "Easy",
        "explanation": "Tree traversal means visiting every node in a particular order. Inorder visits left, root, right. Preorder visits root, left, right. Postorder visits left, right, root.",
        "keyPoints": [
            "Inorder: Left, Root, Right.",
            "Preorder: Root, Left, Right.",
            "Postorder: Left, Right, Root.",
            "Each traversal visits every node once.",
            "Recursive traversal uses the call stack."
        ],
        "pseudocode": """INORDER(node)
    IF node is NULL RETURN
    INORDER(node.left)
    VISIT node
    INORDER(node.right)

PREORDER(node)
    IF node is NULL RETURN
    VISIT node
    PREORDER(node.left)
    PREORDER(node.right)

POSTORDER(node)
    IF node is NULL RETURN
    POSTORDER(node.left)
    POSTORDER(node.right)
    VISIT node""",
        "example": {
            "input": "Tree: root 1; left child 2; right child 3",
            "output": "Inorder: 2 1 3; Preorder: 1 2 3; Postorder: 2 3 1",
            "explanation": "The same tree produces different sequences depending on the traversal order."
        },
        "implementations": {
            "Java": """class Node {
    int data;
    Node left, right;

    Node(int data) {
        this.data = data;
    }
}

public class Main {
    static void inorder(Node node) {
        if (node == null) return;
        inorder(node.left);
        System.out.print(node.data + " ");
        inorder(node.right);
    }

    static void preorder(Node node) {
        if (node == null) return;
        System.out.print(node.data + " ");
        preorder(node.left);
        preorder(node.right);
    }

    static void postorder(Node node) {
        if (node == null) return;
        postorder(node.left);
        postorder(node.right);
        System.out.print(node.data + " ");
    }

    public static void main(String[] args) {
        Node root = new Node(1);
        root.left = new Node(2);
        root.right = new Node(3);

        inorder(root);
        System.out.println();
        preorder(root);
        System.out.println();
        postorder(root);
    }
}""",
            "Python": """class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def inorder(node):
    if node is None:
        return
    inorder(node.left)
    print(node.data, end=" ")
    inorder(node.right)

def preorder(node):
    if node is None:
        return
    print(node.data, end=" ")
    preorder(node.left)
    preorder(node.right)

def postorder(node):
    if node is None:
        return
    postorder(node.left)
    postorder(node.right)
    print(node.data, end=" ")

root = Node(1)
root.left = Node(2)
root.right = Node(3)

inorder(root)
print()
preorder(root)
print()
postorder(root)""",
            "C": """#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node *left, *right;
};

struct Node *createNode(int data) {
    struct Node *node = malloc(sizeof(struct Node));
    if (!node) return NULL;
    node->data = data;
    node->left = node->right = NULL;
    return node;
}

void inorder(struct Node *node) {
    if (!node) return;
    inorder(node->left);
    printf("%d ", node->data);
    inorder(node->right);
}

void preorder(struct Node *node) {
    if (!node) return;
    printf("%d ", node->data);
    preorder(node->left);
    preorder(node->right);
}

void postorder(struct Node *node) {
    if (!node) return;
    postorder(node->left);
    postorder(node->right);
    printf("%d ", node->data);
}

void freeTree(struct Node *node) {
    if (!node) return;
    freeTree(node->left);
    freeTree(node->right);
    free(node);
}

int main(void) {
    struct Node *root = createNode(1);
    if (!root) return 1;
    root->left = createNode(2);
    root->right = createNode(3);

    inorder(root);
    printf("\\n");
    preorder(root);
    printf("\\n");
    postorder(root);
    printf("\\n");

    freeTree(root);
    return 0;
}"""
        },
        "complexity": {"time": "O(n) for each traversal", "space": "O(h) recursive call stack, where h is tree height"},
        "commonMistakes": [
            "Mixing up the order of visiting the root.",
            "Forgetting the null-node base case.",
            "Assuming recursive traversal always uses O(log n) stack space."
        ]
    },
    {
        "lessonId": "TREES_03",
        "title": "Level Order Traversal",
        "sequence": 3,
        "difficulty": "Medium",
        "explanation": "Level order traversal visits nodes level by level, from left to right. It uses a queue: process the front node, then add its existing children to the queue.",
        "keyPoints": [
            "Level order traversal is also called breadth-first traversal.",
            "A queue follows First In, First Out.",
            "Visit each node before adding its children.",
            "The traversal takes O(n) time."
        ],
        "pseudocode": """IF root is NULL RETURN

CREATE empty queue
ADD root TO queue

WHILE queue is not empty
    node = REMOVE front of queue
    VISIT node

    IF node.left exists
        ADD node.left TO queue

    IF node.right exists
        ADD node.right TO queue""",
        "example": {
            "input": "Tree: root 1; children 2 and 3; node 2 has children 4 and 5",
            "output": "1 2 3 4 5",
            "explanation": "Nodes are visited one level at a time, from left to right."
        },
        "implementations": {
            "Java": """import java.util.*;

class Node {
    int data;
    Node left, right;

    Node(int data) {
        this.data = data;
    }
}

public class Main {
    static void levelOrder(Node root) {
        if (root == null) return;

        Queue<Node> queue = new LinkedList<>();
        queue.add(root);

        while (!queue.isEmpty()) {
            Node current = queue.remove();
            System.out.print(current.data + " ");

            if (current.left != null) queue.add(current.left);
            if (current.right != null) queue.add(current.right);
        }
    }

    public static void main(String[] args) {
        Node root = new Node(1);
        root.left = new Node(2);
        root.right = new Node(3);
        root.left.left = new Node(4);
        root.left.right = new Node(5);

        levelOrder(root);
    }
}""",
            "Python": """from collections import deque

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def level_order(root):
    if root is None:
        return

    queue = deque([root])

    while queue:
        current = queue.popleft()
        print(current.data, end=" ")

        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

level_order(root)""",
            "C": """#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node *left, *right;
};

struct Node *createNode(int data) {
    struct Node *node = malloc(sizeof(struct Node));
    if (!node) return NULL;
    node->data = data;
    node->left = node->right = NULL;
    return node;
}

void levelOrder(struct Node *root) {
    if (!root) return;

    struct Node *queue[100];
    int front = 0, rear = 0;
    queue[rear++] = root;

    while (front < rear) {
        struct Node *current = queue[front++];
        printf("%d ", current->data);

        if (current->left && rear < 100)
            queue[rear++] = current->left;

        if (current->right && rear < 100)
            queue[rear++] = current->right;
    }
}

void freeTree(struct Node *node) {
    if (!node) return;
    freeTree(node->left);
    freeTree(node->right);
    free(node);
}

int main(void) {
    struct Node *root = createNode(1);
    if (!root) return 1;
    root->left = createNode(2);
    root->right = createNode(3);
    root->left->left = createNode(4);
    root->left->right = createNode(5);

    levelOrder(root);
    printf("\\n");

    freeTree(root);
    return 0;
}"""
        },
        "complexity": {"time": "O(n)", "space": "O(w), where w is the maximum width of the tree"},
        "commonMistakes": [
            "Using a stack instead of a queue.",
            "Adding null children to the queue.",
            "Forgetting to process both left and right children.",
            "Ignoring queue capacity in a fixed-size C implementation."
        ]
    },
    {
        "lessonId": "TREES_04",
        "title": "Height and Maximum Depth of a Binary Tree",
        "sequence": 4,
        "difficulty": "Easy",
        "explanation": "The maximum depth of a binary tree is the number of nodes on the longest path from the root to a leaf. This lesson uses node-counting height, so an empty tree has height 0 and a leaf has height 1.",
        "keyPoints": [
            "An empty tree has height 0 using the node-counting convention.",
            "A leaf node has height 1.",
            "Calculate the height of the left and right subtrees.",
            "Height is 1 plus the larger subtree height."
        ],
        "pseudocode": """FUNCTION height(node)
    IF node is NULL
        RETURN 0

    leftHeight = height(node.left)
    rightHeight = height(node.right)

    RETURN 1 + MAX(leftHeight, rightHeight)""",
        "example": {
            "input": "Tree: 1 has children 2 and 3; node 2 has child 4",
            "output": "3",
            "explanation": "The longest root-to-leaf path contains three nodes: 1, 2, and 4."
        },
        "implementations": {
            "Java": """class Node {
    int data;
    Node left, right;

    Node(int data) {
        this.data = data;
    }
}

public class Main {
    static int height(Node node) {
        if (node == null) return 0;

        int leftHeight = height(node.left);
        int rightHeight = height(node.right);

        return 1 + Math.max(leftHeight, rightHeight);
    }

    public static void main(String[] args) {
        Node root = new Node(1);
        root.left = new Node(2);
        root.right = new Node(3);
        root.left.left = new Node(4);

        System.out.println(height(root));
    }
}""",
            "Python": """class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def height(node):
    if node is None:
        return 0

    left_height = height(node.left)
    right_height = height(node.right)

    return 1 + max(left_height, right_height)

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)

print(height(root))""",
            "C": """#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node *left, *right;
};

struct Node *createNode(int data) {
    struct Node *node = malloc(sizeof(struct Node));
    if (!node) return NULL;
    node->data = data;
    node->left = node->right = NULL;
    return node;
}

int max(int a, int b) {
    return a > b ? a : b;
}

int height(struct Node *node) {
    if (!node) return 0;

    int leftHeight = height(node->left);
    int rightHeight = height(node->right);

    return 1 + max(leftHeight, rightHeight);
}

void freeTree(struct Node *node) {
    if (!node) return;
    freeTree(node->left);
    freeTree(node->right);
    free(node);
}

int main(void) {
    struct Node *root = createNode(1);
    if (!root) return 1;
    root->left = createNode(2);
    root->right = createNode(3);
    root->left->left = createNode(4);

    printf("%d\\n", height(root));

    freeTree(root);
    return 0;
}"""
        },
        "complexity": {"time": "O(n)", "space": "O(h) recursive call stack"},
        "commonMistakes": [
            "Mixing node-counting height with edge-counting height.",
            "Returning 1 for an empty tree when using node-counting height.",
            "Calculating only the left subtree height."
        ]
    },
    {
        "lessonId": "TREES_05",
        "title": "Count Nodes and Leaf Nodes",
        "sequence": 5,
        "difficulty": "Easy",
        "explanation": "A binary tree can be analyzed by counting all its nodes or only its leaf nodes. A leaf is a node whose left and right children are both absent.",
        "keyPoints": [
            "An empty tree contains zero nodes.",
            "Total nodes = 1 + left subtree nodes + right subtree nodes.",
            "A leaf has no left or right child.",
            "Count leaves by checking both children."
        ],
        "pseudocode": """FUNCTION countNodes(node)
    IF node is NULL RETURN 0
    RETURN 1 + countNodes(node.left) + countNodes(node.right)

FUNCTION countLeaves(node)
    IF node is NULL RETURN 0
    IF node.left is NULL AND node.right is NULL
        RETURN 1
    RETURN countLeaves(node.left) + countLeaves(node.right)""",
        "example": {
            "input": "Tree: root 1; children 2 and 3; node 2 has child 4",
            "output": "Total nodes: 4; Leaf nodes: 2",
            "explanation": "The leaf nodes are 3 and 4."
        },
        "implementations": {
            "Java": """class Node {
    int data;
    Node left, right;

    Node(int data) {
        this.data = data;
    }
}

public class Main {
    static int countNodes(Node node) {
        if (node == null) return 0;
        return 1 + countNodes(node.left) + countNodes(node.right);
    }

    static int countLeaves(Node node) {
        if (node == null) return 0;

        if (node.left == null && node.right == null)
            return 1;

        return countLeaves(node.left) + countLeaves(node.right);
    }

    public static void main(String[] args) {
        Node root = new Node(1);
        root.left = new Node(2);
        root.right = new Node(3);
        root.left.left = new Node(4);

        System.out.println(countNodes(root));
        System.out.println(countLeaves(root));
    }
}""",
            "Python": """class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def count_nodes(node):
    if node is None:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)

def count_leaves(node):
    if node is None:
        return 0

    if node.left is None and node.right is None:
        return 1

    return count_leaves(node.left) + count_leaves(node.right)

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)

print(count_nodes(root))
print(count_leaves(root))""",
            "C": """#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node *left, *right;
};

struct Node *createNode(int data) {
    struct Node *node = malloc(sizeof(struct Node));
    if (!node) return NULL;
    node->data = data;
    node->left = node->right = NULL;
    return node;
}

int countNodes(struct Node *node) {
    if (!node) return 0;
    return 1 + countNodes(node->left) + countNodes(node->right);
}

int countLeaves(struct Node *node) {
    if (!node) return 0;

    if (!node->left && !node->right)
        return 1;

    return countLeaves(node->left) + countLeaves(node->right);
}

void freeTree(struct Node *node) {
    if (!node) return;
    freeTree(node->left);
    freeTree(node->right);
    free(node);
}

int main(void) {
    struct Node *root = createNode(1);
    if (!root) return 1;
    root->left = createNode(2);
    root->right = createNode(3);
    root->left->left = createNode(4);

    printf("%d\\n", countNodes(root));
    printf("%d\\n", countLeaves(root));

    freeTree(root);
    return 0;
}"""
        },
        "complexity": {"time": "O(n) for each count", "space": "O(h) recursive call stack"},
        "commonMistakes": [
            "Counting nodes with one child as leaves.",
            "Forgetting the null-node base case.",
            "Counting the root separately and accidentally adding it twice."
        ]
    },
    {
        "lessonId": "TREES_06",
        "title": "Search for a Value in a Binary Tree",
        "sequence": 6,
        "difficulty": "Easy",
        "explanation": "A general binary tree does not guarantee that values are ordered. To find a value, recursively or iteratively search the current node and its subtrees. This simple recursive method checks the current node, then the left and right subtrees.",
        "keyPoints": [
            "A general binary tree has no automatic sorted order.",
            "Check whether the current node contains the target.",
            "Search the left and right subtrees.",
            "Worst-case search time is O(n).",
            "A Binary Search Tree has an ordering property and is covered separately."
        ],
        "pseudocode": """FUNCTION search(node, target)
    IF node is NULL
        RETURN false

    IF node.data == target
        RETURN true

    IF search(node.left, target)
        RETURN true

    RETURN search(node.right, target)""",
        "example": {
            "input": "Tree: root 1; children 2 and 3; search target 3",
            "output": "Found",
            "explanation": "The target value exists in the right subtree."
        },
        "implementations": {
            "Java": """class Node {
    int data;
    Node left, right;

    Node(int data) {
        this.data = data;
    }
}

public class Main {
    static boolean search(Node node, int target) {
        if (node == null) return false;
        if (node.data == target) return true;

        return search(node.left, target) ||
               search(node.right, target);
    }

    public static void main(String[] args) {
        Node root = new Node(1);
        root.left = new Node(2);
        root.right = new Node(3);

        System.out.println(search(root, 3) ? "Found" : "Not Found");
    }
}""",
            "Python": """class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def search(node, target):
    if node is None:
        return False

    if node.data == target:
        return True

    return search(node.left, target) or search(node.right, target)

root = Node(1)
root.left = Node(2)
root.right = Node(3)

print("Found" if search(root, 3) else "Not Found")""",
            "C": """#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node *left, *right;
};

struct Node *createNode(int data) {
    struct Node *node = malloc(sizeof(struct Node));
    if (!node) return NULL;
    node->data = data;
    node->left = node->right = NULL;
    return node;
}

int search(struct Node *node, int target) {
    if (!node) return 0;
    if (node->data == target) return 1;

    return search(node->left, target) ||
           search(node->right, target);
}

void freeTree(struct Node *node) {
    if (!node) return;
    freeTree(node->left);
    freeTree(node->right);
    free(node);
}

int main(void) {
    struct Node *root = createNode(1);
    if (!root) return 1;
    root->left = createNode(2);
    root->right = createNode(3);

    printf("%s\\n", search(root, 3) ? "Found" : "Not Found");

    freeTree(root);
    return 0;
}"""
        },
        "complexity": {"time": "O(n) worst case", "space": "O(h) recursive call stack"},
        "commonMistakes": [
            "Applying BST ordering rules to an ordinary binary tree.",
            "Forgetting to search one of the subtrees.",
            "Not handling an empty tree."
        ]
    }
]

data = {
    "topicId": "trees",
    "topicName": "Trees",
    "lessons": lessons
}

for folder in [
    Path("resources/dsa/learning-materials"),
    Path("frontend/public/data/dsa/learning-materials")
]:
    folder.mkdir(parents=True, exist_ok=True)
    output = folder / "trees.json"
    output.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8"
    )
    print(f"Generated: {output} | Lessons: {len(lessons)}")

print("Trees learning materials generated successfully.")
