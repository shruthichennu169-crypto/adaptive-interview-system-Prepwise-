
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def make_lesson(id, title, explanation, key_points, pseudocode, example,
                java, python, c, time_complexity, space_complexity, mistakes):
    return {
        "id": id,
        "title": title,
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


lessons = [
    make_lesson(
        "BST_01", "BST Properties and Fundamentals",
        "A Binary Search Tree is a binary tree where values smaller than a node go to its left subtree and larger values go to its right subtree. Inorder traversal produces sorted values.",
        [
            "Each node has at most two children.",
            "Left subtree values are smaller than the node.",
            "Right subtree values are larger than the node.",
            "Inorder traversal produces sorted order.",
            "A BST can become skewed."
        ],
        "Create nodes and place smaller values on the left and larger values on the right.",
        "For 8, 3, 10: 8 is the root, 3 is its left child and 10 is its right child.",
        """class Node {
    int data;
    Node left, right;
    Node(int data) { this.data = data; }
}
static void inorder(Node root) {
    if (root == null) return;
    inorder(root.left);
    System.out.print(root.data + " ");
    inorder(root.right);
}""",
        """class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def inorder(root):
    if root is None:
        return
    inorder(root.left)
    print(root.data, end=" ")
    inorder(root.right)""",
        """#include <stdio.h>
#include <stdlib.h>
struct Node {
    int data;
    struct Node *left, *right;
};
struct Node* createNode(int data) {
    struct Node* node = malloc(sizeof(struct Node));
    if (node == NULL) return NULL;
    node->data = data;
    node->left = node->right = NULL;
    return node;
}
void inorder(struct Node* root) {
    if (root == NULL) return;
    inorder(root->left);
    printf("%d ", root->data);
    inorder(root->right);
}""",
        "O(n) for a full traversal",
        "O(h) recursive stack",
        [
            "Assuming every binary tree is a BST.",
            "Checking only direct children instead of entire subtrees.",
            "Assuming every BST is balanced."
        ]
    ),
    make_lesson(
        "BST_02", "Searching in a BST",
        "Compare the target with the current node. Move left if the target is smaller and right if it is larger. Stop when the target is found or the current node is null.",
        [
            "Compare target and current value.",
            "Move left for smaller targets.",
            "Move right for larger targets.",
            "Stop at a match or null.",
            "Search takes O(h) time."
        ],
        "If null, return false. If equal, return true. Otherwise search the appropriate subtree.",
        "In a tree with root 8 and right child 10, searching for 10 checks 8 and then 10.",
        """static boolean search(Node root, int target) {
    if (root == null) return false;
    if (root.data == target) return true;
    if (target < root.data)
        return search(root.left, target);
    return search(root.right, target);
}""",
        """def search(root, target):
    if root is None:
        return False
    if root.data == target:
        return True
    if target < root.data:
        return search(root.left, target)
    return search(root.right, target)""",
        """int search(struct Node* root, int target) {
    if (root == NULL) return 0;
    if (root->data == target) return 1;
    if (target < root->data)
        return search(root->left, target);
    return search(root->right, target);
}""",
        "O(h); O(log n) balanced, O(n) skewed",
        "O(h) recursive stack",
        [
            "Searching both subtrees unnecessarily.",
            "Forgetting the null base case.",
            "Assuming search is always O(log n)."
        ]
    ),
    make_lesson(
        "BST_03", "Inserting a Node into a BST",
        "Insertion follows BST comparisons. Create a new node when the correct empty position is reached. This implementation ignores duplicate values.",
        [
            "Start at the root.",
            "Move left for smaller values.",
            "Move right for larger values.",
            "Insert at a null position.",
            "Return the updated subtree root."
        ],
        "If root is null, create a node. Otherwise recursively insert left or right and return root.",
        "Insert 6 into a tree with root 8 and left child 3. It becomes the right child of 3.",
        """static Node insert(Node root, int value) {
    if (root == null) return new Node(value);
    if (value < root.data)
        root.left = insert(root.left, value);
    else if (value > root.data)
        root.right = insert(root.right, value);
    return root;
}""",
        """def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.data:
        root.left = insert(root.left, value)
    elif value > root.data:
        root.right = insert(root.right, value)
    return root""",
        """struct Node* insert(struct Node* root, int value) {
    if (root == NULL) return createNode(value);
    if (value < root->data)
        root->left = insert(root->left, value);
    else if (value > root->data)
        root->right = insert(root->right, value);
    return root;
}""",
        "O(h); O(log n) balanced, O(n) skewed",
        "O(h) recursive stack",
        [
            "Not reconnecting the returned subtree.",
            "Forgetting to return the root.",
            "Handling duplicates inconsistently."
        ]
    ),
    make_lesson(
        "BST_04", "Deleting a Node from a BST",
        "Deletion has three cases: a leaf is removed, a node with one child is replaced by that child, and a node with two children is replaced by its inorder successor.",
        [
            "Find the node to delete.",
            "Leaf node: return null.",
            "One child: return that child.",
            "Two children: copy the smallest value in the right subtree.",
            "Delete the successor after copying it."
        ],
        "Search for the key. Apply the matching case. For two children, find the minimum of the right subtree and delete that successor.",
        "When deleting 8, if the smallest value in its right subtree is 9, replace 8 with 9.",
        """static Node minNode(Node node) {
    while (node.left != null) node = node.left;
    return node;
}
static Node delete(Node root, int key) {
    if (root == null) return null;
    if (key < root.data)
        root.left = delete(root.left, key);
    else if (key > root.data)
        root.right = delete(root.right, key);
    else {
        if (root.left == null) return root.right;
        if (root.right == null) return root.left;
        Node successor = minNode(root.right);
        root.data = successor.data;
        root.right = delete(root.right, successor.data);
    }
    return root;
}""",
        """def min_node(node):
    while node.left is not None:
        node = node.left
    return node

def delete(root, key):
    if root is None:
        return None
    if key < root.data:
        root.left = delete(root.left, key)
    elif key > root.data:
        root.right = delete(root.right, key)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        successor = min_node(root.right)
        root.data = successor.data
        root.right = delete(root.right, successor.data)
    return root""",
        """struct Node* minNode(struct Node* node) {
    while (node->left != NULL) node = node->left;
    return node;
}
struct Node* deleteNode(struct Node* root, int key) {
    if (root == NULL) return NULL;
    if (key < root->data)
        root->left = deleteNode(root->left, key);
    else if (key > root->data)
        root->right = deleteNode(root->right, key);
    else {
        if (root->left == NULL) return root->right;
        if (root->right == NULL) return root->left;
        struct Node* successor = minNode(root->right);
        root->data = successor->data;
        root->right = deleteNode(root->right, successor->data);
    }
    return root;
}""",
        "O(h); O(log n) balanced, O(n) skewed",
        "O(h) recursive stack",
        [
            "Handling only leaf deletion.",
            "Not deleting the successor after copying it.",
            "Not reconnecting the updated subtree."
        ]
    ),
    make_lesson(
        "BST_05", "Finding Minimum and Maximum in a BST",
        "The minimum value is stored in the leftmost node. The maximum value is stored in the rightmost node.",
        [
            "Minimum: keep moving left.",
            "Maximum: keep moving right.",
            "An empty tree has no minimum or maximum.",
            "Both operations take O(h) time.",
            "Iterative traversal uses O(1) auxiliary space."
        ],
        "For minimum, follow left pointers until null. For maximum, follow right pointers until null.",
        "For values 8, 3, 10, 1, minimum is 1 and maximum is 10.",
        """static Node findMin(Node root) {
    if (root == null) return null;
    while (root.left != null) root = root.left;
    return root;
}
static Node findMax(Node root) {
    if (root == null) return null;
    while (root.right != null) root = root.right;
    return root;
}""",
        """def find_min(root):
    if root is None:
        return None
    while root.left is not None:
        root = root.left
    return root

def find_max(root):
    if root is None:
        return None
    while root.right is not None:
        root = root.right
    return root""",
        """struct Node* findMin(struct Node* root) {
    if (root == NULL) return NULL;
    while (root->left != NULL) root = root->left;
    return root;
}
struct Node* findMax(struct Node* root) {
    if (root == NULL) return NULL;
    while (root->right != NULL) root = root->right;
    return root;
}""",
        "O(h); O(log n) balanced, O(n) skewed",
        "O(1) auxiliary space",
        [
            "Returning the root instead of the leftmost node.",
            "Not checking for an empty tree.",
            "Confusing the maximum node with the deepest node."
        ]
    ),
    make_lesson(
        "BST_06", "Validating a Binary Search Tree",
        "A valid BST must obey its ordering rule throughout every subtree. Passing lower and upper bounds to each recursive call checks the entire tree.",
        [
            "Each node must be greater than its lower bound.",
            "Each node must be smaller than its upper bound.",
            "The left subtree receives the node value as upper bound.",
            "The right subtree receives the node value as lower bound.",
            "This implementation does not allow duplicates."
        ],
        "An empty tree is valid. Reject values outside the allowed range. Recursively validate left and right subtrees with updated bounds.",
        "A root 8 with left child 3 and right child 10 is valid. A value 9 in the left subtree of 8 makes it invalid.",
        """static boolean isValid(Node node, long low, long high) {
    if (node == null) return true;
    if (node.data <= low || node.data >= high) return false;
    return isValid(node.left, low, node.data)
        && isValid(node.right, node.data, high);
}
static boolean isBST(Node root) {
    return isValid(root, Long.MIN_VALUE, Long.MAX_VALUE);
}""",
        """def is_valid(node, low=float("-inf"), high=float("inf")):
    if node is None:
        return True
    if not (low < node.data < high):
        return False
    return (is_valid(node.left, low, node.data)
            and is_valid(node.right, node.data, high))

def is_bst(root):
    return is_valid(root)""",
        """#include <limits.h>
int isValid(struct Node* node, long long low, long long high) {
    if (node == NULL) return 1;
    if (node->data <= low || node->data >= high) return 0;
    return isValid(node->left, low, node->data) &&
           isValid(node->right, node->data, high);
}
int isBST(struct Node* root) {
    return isValid(root, LLONG_MIN, LLONG_MAX);
}""",
        "O(n), every node is visited once",
        "O(h) recursive stack",
        [
            "Checking only immediate children.",
            "Using incorrect bounds in recursive calls.",
            "Not deciding how duplicates should be handled."
        ]
    )
]


data = {
    "topicId": "bst",
    "topicName": "Binary Search Trees",
    "lessons": lessons
}

paths = [
    ROOT / "resources/dsa/learning-materials/bst.json",
    ROOT / "frontend/public/data/dsa/learning-materials/bst.json"
]

for path in paths:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8"
    )

assert len(lessons) == 6
assert len({item["id"] for item in lessons}) == 6

for item in lessons:
    assert item["title"]
    assert item["explanation"]
    assert item["keyPoints"]
    assert item["pseudocode"]
    assert item["example"]
    assert item["complexity"]["time"]
    assert item["complexity"]["space"]
    assert item["commonMistakes"]
    assert set(item["implementations"]) == {"Java", "Python", "C"}
    for code in item["implementations"].values():
        assert code.strip()

for path in paths:
    loaded = json.loads(path.read_text(encoding="utf-8"))
    assert loaded["topicId"] == "bst"
    assert len(loaded["lessons"]) == 6
    print(f"VALID: {path.relative_to(ROOT)}")
    print(f"Lessons: {len(loaded['lessons'])}")

print("ALL BST CHECKS PASSED")
