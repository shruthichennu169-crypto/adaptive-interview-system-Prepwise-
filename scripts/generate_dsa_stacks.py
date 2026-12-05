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
        "STACK_01", "Stack Fundamentals", 1, "Easy",
        "A stack is a linear data structure that follows LIFO (Last In, First Out). The element inserted last is removed first. Insertion is called push and deletion is called pop.",
        [
            "Stack follows LIFO order.",
            "Push inserts an element at the top.",
            "Pop removes the top element.",
            "Peek or top returns the top element without removing it.",
            "Underflow occurs when removing from an empty stack."
        ],
        "Create an empty stack.\nFor push, insert an element at the top.\nFor pop, remove the top element if the stack is not empty.\nFor peek, return the top element without removing it.",
        "Push 10, 20, 30.\nStack top: 30\nPop removes 30.\nNew top: 20",
        """import java.util.Stack;

class StackDemo {
    public static void main(String[] args) {
        Stack<Integer> stack = new Stack<>();

        stack.push(10);
        stack.push(20);
        stack.push(30);

        System.out.println(stack.peek());
        System.out.println(stack.pop());
        System.out.println(stack.peek());
    }
}""",
        """stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print(stack[-1])
print(stack.pop())
print(stack[-1])""",
        """#include <stdio.h>

#define MAX 100

int stack[MAX];
int top = -1;

void push(int value) {
    if (top == MAX - 1) {
        printf("Stack Overflow\\n");
        return;
    }
    stack[++top] = value;
}

int pop(void) {
    if (top == -1) {
        printf("Stack Underflow\\n");
        return -1;
    }
    return stack[top--];
}

int peek(void) {
    if (top == -1) return -1;
    return stack[top];
}""",
        "Push, pop and peek: O(1)",
        "O(n) for storing n elements",
        [
            "Confusing LIFO with FIFO.",
            "Popping from an empty stack.",
            "Accessing the top element without checking whether the stack is empty."
        ]
    ),

    lesson(
        "STACK_02", "Stack Implementation Using Arrays", 2, "Easy",
        "An array can implement a stack by maintaining an integer top that stores the index of the last inserted element. The stack is empty when top is -1.",
        [
            "Initialize top to -1.",
            "Push increments top before storing.",
            "Pop returns the element and decrements top.",
            "Check top against MAX - 1 before pushing.",
            "Check top against -1 before popping."
        ],
        "Initialize top = -1.\nPush: if top == capacity - 1, report overflow; otherwise increment top and store the value.\nPop: if top == -1, report underflow; otherwise return stack[top] and decrement top.",
        "Capacity = 5\nPush 10, 20, 30.\nArray: [10, 20, 30]\nTop index: 2\nPop returns 30.",
        """class ArrayStack {
    private int[] stack;
    private int top;

    ArrayStack(int capacity) {
        stack = new int[capacity];
        top = -1;
    }

    void push(int value) {
        if (top == stack.length - 1) {
            System.out.println("Overflow");
            return;
        }
        stack[++top] = value;
    }

    int pop() {
        if (top == -1) {
            throw new IllegalStateException("Underflow");
        }
        return stack[top--];
    }

    int peek() {
        if (top == -1) {
            throw new IllegalStateException("Empty stack");
        }
        return stack[top];
    }
}""",
        """class ArrayStack:
    def __init__(self, capacity):
        self.stack = [0] * capacity
        self.top = -1

    def push(self, value):
        if self.top == len(self.stack) - 1:
            raise OverflowError("Stack full")
        self.top += 1
        self.stack[self.top] = value

    def pop(self):
        if self.top == -1:
            raise IndexError("Stack empty")
        value = self.stack[self.top]
        self.top -= 1
        return value

    def peek(self):
        if self.top == -1:
            raise IndexError("Stack empty")
        return self.stack[self.top]""",
        """#include <stdio.h>

#define MAX 100

typedef struct {
    int items[MAX];
    int top;
} Stack;

void initialize(Stack* s) {
    s->top = -1;
}

int push(Stack* s, int value) {
    if (s->top == MAX - 1) return 0;
    s->items[++s->top] = value;
    return 1;
}

int pop(Stack* s, int* result) {
    if (s->top == -1) return 0;
    *result = s->items[s->top--];
    return 1;
}

int peek(Stack* s, int* result) {
    if (s->top == -1) return 0;
    *result = s->items[s->top];
    return 1;
}""",
        "Push, pop and peek: O(1)",
        "O(n) for an array of capacity n",
        [
            "Starting top at 0 instead of -1.",
            "Checking overflow after writing to the array.",
            "Decrementing top before retrieving the popped value."
        ]
    ),

    lesson(
        "STACK_03", "Stack Implementation Using Linked Lists", 3, "Medium",
        "A linked-list stack stores elements in nodes. The head node represents the top of the stack. Push and pop operate at the head, so both operations take constant time.",
        [
            "The head pointer represents the stack top.",
            "Push inserts a new node at the head.",
            "Pop removes the head node.",
            "An empty stack has head equal to NULL or None.",
            "A linked-list stack grows dynamically until memory is exhausted."
        ],
        "Push: create a node, set its next to top, then update top.\nPop: if top is null, report underflow; otherwise save top.data, move top to top.next and return the saved value.",
        "Push 10, 20, 30.\nTop -> 30 -> 20 -> 10 -> NULL\nPop returns 30.",
        """class Node {
    int data;
    Node next;

    Node(int data) {
        this.data = data;
    }
}

class LinkedStack {
    Node top;

    void push(int value) {
        Node node = new Node(value);
        node.next = top;
        top = node;
    }

    int pop() {
        if (top == null) {
            throw new IllegalStateException("Stack empty");
        }

        int value = top.data;
        top = top.next;
        return value;
    }

    int peek() {
        if (top == null) {
            throw new IllegalStateException("Stack empty");
        }
        return top.data;
    }
}""",
        """class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedStack:
    def __init__(self):
        self.top = None

    def push(self, value):
        node = Node(value)
        node.next = self.top
        self.top = node

    def pop(self):
        if self.top is None:
            raise IndexError("Stack empty")

        value = self.top.data
        self.top = self.top.next
        return value

    def peek(self):
        if self.top is None:
            raise IndexError("Stack empty")
        return self.top.data""",
        """#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node* next;
};

typedef struct {
    struct Node* top;
} Stack;

void initialize(Stack* s) {
    s->top = NULL;
}

int push(Stack* s, int value) {
    struct Node* node = malloc(sizeof(struct Node));
    if (node == NULL) return 0;

    node->data = value;
    node->next = s->top;
    s->top = node;
    return 1;
}

int pop(Stack* s, int* result) {
    if (s->top == NULL) return 0;

    struct Node* temp = s->top;
    *result = temp->data;
    s->top = temp->next;
    free(temp);
    return 1;
}""",
        "Push and pop: O(1)",
        "O(n) for n stored nodes",
        [
            "Inserting at the tail instead of the head.",
            "Losing the remaining list while updating the top pointer.",
            "Forgetting to free removed nodes in C."
        ]
    ),

    lesson(
        "STACK_04", "Balanced Parentheses", 4, "Medium",
        "A stack can check whether brackets are balanced. Every opening bracket must have a matching closing bracket in the correct order.",
        [
            "Push opening brackets onto the stack.",
            "For a closing bracket, the stack must not be empty.",
            "The top opening bracket must match the closing bracket.",
            "The stack must be empty after processing the entire expression.",
            "The algorithm supports (), {} and []."
        ],
        "Create an empty stack.\nFor every character:\n    If it is an opening bracket, push it.\n    If it is a closing bracket, check the stack top.\n    If no matching opening bracket exists, return false.\nReturn true only if the stack is empty.",
        "Expression: {[()]}\nEvery closing bracket matches the latest unmatched opening bracket.\nResult: Balanced",
        """import java.util.Stack;

class BalancedBrackets {
    static boolean isBalanced(String s) {
        Stack<Character> stack = new Stack<>();

        for (char ch : s.toCharArray()) {
            if (ch == '(' || ch == '{' || ch == '[') {
                stack.push(ch);
            } else if (ch == ')' || ch == '}' || ch == ']') {
                if (stack.isEmpty()) return false;

                char open = stack.pop();

                if ((ch == ')' && open != '(') ||
                    (ch == '}' && open != '{') ||
                    (ch == ']' && open != '[')) {
                    return false;
                }
            }
        }

        return stack.isEmpty();
    }
}""",
        """def is_balanced(s):
    stack = []
    matching = {')': '(', '}': '{', ']': '['}

    for ch in s:
        if ch in "({[":
            stack.append(ch)
        elif ch in ")}]":
            if not stack or stack.pop() != matching[ch]:
                return False

    return len(stack) == 0""",
        """#include <stdio.h>
#include <string.h>

#define MAX 1000

int isBalanced(const char* s) {
    char stack[MAX];
    int top = -1;

    for (int i = 0; s[i] != '\\0'; i++) {
        char ch = s[i];

        if (ch == '(' || ch == '{' || ch == '[') {
            if (top == MAX - 1) return 0;
            stack[++top] = ch;
        } else if (ch == ')' || ch == '}' || ch == ']') {
            if (top == -1) return 0;

            char open = stack[top--];

            if ((ch == ')' && open != '(') ||
                (ch == '}' && open != '{') ||
                (ch == ']' && open != '[')) {
                return 0;
            }
        }
    }

    return top == -1;
}""",
        "O(n) for n characters",
        "O(n) in the worst case for the stack",
        [
            "Popping without checking whether the stack is empty.",
            "Checking only the number of brackets and not their order.",
            "Forgetting to check whether unmatched opening brackets remain."
        ]
    ),

    lesson(
        "STACK_05", "Infix, Prefix and Postfix Expressions", 5, "Medium",
        "Expressions can be written in infix, prefix or postfix notation. Infix places operators between operands, prefix places operators before operands, and postfix places operators after operands. Postfix expressions can be evaluated using a stack.",
        [
            "Infix: A + B.",
            "Prefix: + A B.",
            "Postfix: A B +.",
            "Postfix evaluation processes operands before applying an operator.",
            "For subtraction and division, operand order matters."
        ],
        "Create an empty stack.\nScan the postfix expression from left to right.\nIf the token is an operand, push its value.\nIf it is an operator, pop right operand, then left operand.\nApply the operator and push the result.\nThe final stack value is the answer.",
        "Postfix: 2 3 4 * +\nPush 2, push 3, push 4.\nApply 3 * 4 = 12.\nApply 2 + 12 = 14.\nResult: 14",
        """import java.util.Stack;

class PostfixEvaluation {
    static int evaluate(String[] tokens) {
        Stack<Integer> stack = new Stack<>();

        for (String token : tokens) {
            if (token.matches("-?\\\\d+")) {
                stack.push(Integer.parseInt(token));
            } else {
                if (stack.size() < 2) {
                    throw new IllegalArgumentException("Invalid expression");
                }

                int right = stack.pop();
                int left = stack.pop();

                switch (token) {
                    case "+" -> stack.push(left + right);
                    case "-" -> stack.push(left - right);
                    case "*" -> stack.push(left * right);
                    case "/" -> stack.push(left / right);
                    default -> throw new IllegalArgumentException("Invalid operator");
                }
            }
        }

        if (stack.size() != 1) {
            throw new IllegalArgumentException("Invalid expression");
        }

        return stack.pop();
    }
}""",
        """def evaluate_postfix(tokens):
    stack = []

    for token in tokens:
        if token.lstrip("-").isdigit():
            stack.append(int(token))
        else:
            if len(stack) < 2:
                raise ValueError("Invalid expression")

            right = stack.pop()
            left = stack.pop()

            if token == "+":
                stack.append(left + right)
            elif token == "-":
                stack.append(left - right)
            elif token == "*":
                stack.append(left * right)
            elif token == "/":
                stack.append(int(left / right))
            else:
                raise ValueError("Invalid operator")

    if len(stack) != 1:
        raise ValueError("Invalid expression")

    return stack.pop()""",
        """#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 100

int evaluatePostfix(const char* expression, int* result) {
    int stack[MAX];
    int top = -1;

    char copy[1000];
    if (strlen(expression) >= sizeof(copy)) return 0;
    strcpy(copy, expression);

    char* token = strtok(copy, " ");

    while (token != NULL) {
        char* end;
        long value = strtol(token, &end, 10);

        if (*end == '\\0') {
            if (top == MAX - 1) return 0;
            stack[++top] = (int)value;
        } else {
            if (top < 1) return 0;

            int right = stack[top--];
            int left = stack[top--];
            int answer;

            if (strcmp(token, "+") == 0) answer = left + right;
            else if (strcmp(token, "-") == 0) answer = left - right;
            else if (strcmp(token, "*") == 0) answer = left * right;
            else if (strcmp(token, "/") == 0) {
                if (right == 0) return 0;
                answer = left / right;
            } else return 0;

            stack[++top] = answer;
        }

        token = strtok(NULL, " ");
    }

    if (top != 0) return 0;

    *result = stack[top];
    return 1;
}""",
        "O(n) for n tokens",
        "O(n) in the worst case for the stack",
        [
            "Popping operands in the wrong order.",
            "Not checking that two operands are available.",
            "Ignoring division by zero.",
            "Assuming every expression contains only single-digit operands."
        ]
    ),

    lesson(
        "STACK_06", "Next Greater Element", 6, "Medium",
        "The Next Greater Element problem finds the first element to the right of each array element that is greater than it. A monotonic decreasing stack helps solve it in linear time.",
        [
            "Process array elements from right to left.",
            "Remove stack elements that are less than or equal to the current value.",
            "The remaining top is the next greater element.",
            "If the stack is empty, the answer is -1.",
            "Push the current value after finding its answer."
        ],
        "Create an empty stack.\nTraverse the array from right to left.\nWhile stack is not empty and top <= current element, pop.\nIf stack is empty, answer is -1.\nOtherwise answer is stack top.\nPush current element.",
        "Array: [4, 5, 2, 25]\nNext greater: [5, 25, 25, -1]",
        """import java.util.Stack;
import java.util.Arrays;

class NextGreaterElement {
    static int[] nextGreater(int[] arr) {
        int n = arr.length;
        int[] answer = new int[n];
        Stack<Integer> stack = new Stack<>();

        for (int i = n - 1; i >= 0; i--) {
            while (!stack.isEmpty() &&
                   stack.peek() <= arr[i]) {
                stack.pop();
            }

            answer[i] = stack.isEmpty() ? -1 : stack.peek();
            stack.push(arr[i]);
        }

        return answer;
    }
}""",
        """def next_greater(arr):
    n = len(arr)
    answer = [-1] * n
    stack = []

    for i in range(n - 1, -1, -1):
        while stack and stack[-1] <= arr[i]:
            stack.pop()

        if stack:
            answer[i] = stack[-1]

        stack.append(arr[i])

    return answer""",
        """#include <stdio.h>

void nextGreater(int arr[], int n, int answer[]) {
    int stack[n];
    int top = -1;

    for (int i = n - 1; i >= 0; i--) {
        while (top >= 0 && stack[top] <= arr[i]) {
            top--;
        }

        answer[i] = (top == -1) ? -1 : stack[top];
        stack[++top] = arr[i];
    }
}""",
        "O(n) because each element is pushed and popped at most once",
        "O(n) for the answer array and stack",
        [
            "Traversing from left to right without changing the approach.",
            "Keeping smaller or equal elements in the stack.",
            "Returning the nearest smaller element instead of the greater element.",
            "Forgetting to use -1 when no greater element exists."
        ]
    )
]


def main():
    RESOURCE.mkdir(parents=True, exist_ok=True)
    PUBLIC.mkdir(parents=True, exist_ok=True)

    payload = {
        "topicId": "DSA_STACKS",
        "topicSlug": "stacks",
        "topicName": "Stacks",
        "lessons": LESSONS
    }

    for folder in (RESOURCE, PUBLIC):
        path = folder / "stacks.json"
        path.write_text(
            json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8"
        )
        print(f"Created: {path}")

    print("\nSTACKS BATCH COMPLETED")
    print("Total lessons:", len(LESSONS))
    print("Languages: Java, Python, C")


if __name__ == "__main__":
    if len(LESSONS) != 6:
        raise ValueError(f"Expected 6 lessons, found {len(LESSONS)}")
    main()
