import { arrays }    from "./topic-arrays.js";
import { processes } from "./topic-processes.js";
import { osi }       from "./topic-osi.js";
import { oopBasics } from "./topic-oop.js";

// Generic fallback generator for topics without dedicated content
function makeTopic(id, title, concepts, problems) {
  return { id, title, concepts, problems, quiz: [] };
}

const linkedList = makeTopic("linked-list", "Linked Lists", [
  {
    id: "c1", title: "Singly Linked List",
    explanation: "A linked list is a linear data structure where each node stores a value and a pointer to the next node. Unlike arrays, nodes are not stored contiguously in memory. This makes insertion/deletion at the head O(1) but random access O(n).",
    keyPoints: [
      "Node = { value, next }",
      "Head pointer tracks the first node",
      "Traversal: O(n) — must follow pointers",
      "Insert/delete at head: O(1); at tail: O(n) without tail pointer",
      "No wasted memory — size grows dynamically",
    ],
    code: `class ListNode {
  constructor(val) { this.val = val; this.next = null; }
}

class LinkedList {
  constructor() { this.head = null; this.size = 0; }

  prepend(val) {                    // O(1)
    const node = new ListNode(val);
    node.next = this.head;
    this.head = node;
    this.size++;
  }

  append(val) {                     // O(n)
    const node = new ListNode(val);
    if (!this.head) { this.head = node; this.size++; return; }
    let cur = this.head;
    while (cur.next) cur = cur.next;
    cur.next = node;
    this.size++;
  }

  toArray() {
    const res = [];
    let cur = this.head;
    while (cur) { res.push(cur.val); cur = cur.next; }
    return res;
  }
}

const ll = new LinkedList();
ll.append(1); ll.append(2); ll.append(3);
ll.prepend(0);
console.log(ll.toArray()); // [0,1,2,3]`,
  },
  {
    id: "c2", title: "Fast & Slow Pointers",
    explanation: "The fast/slow pointer (Floyd's cycle detection) technique uses two pointers moving at different speeds. The slow pointer moves one step at a time; the fast pointer moves two. If there is a cycle, they will eventually meet. This also finds the middle of a linked list in O(n) with O(1) space.",
    keyPoints: [
      "Cycle detection: fast meets slow inside the cycle",
      "Middle of list: when fast reaches end, slow is at middle",
      "No extra memory needed — O(1) space",
      "Also used to find the start of a cycle",
    ],
    code: `// Detect cycle — Floyd's algorithm
function hasCycle(head) {
  let slow = head, fast = head;
  while (fast && fast.next) {
    slow = slow.next;
    fast = fast.next.next;
    if (slow === fast) return true;
  }
  return false;
}

// Find middle of linked list
function findMiddle(head) {
  let slow = head, fast = head;
  while (fast && fast.next) {
    slow = slow.next;
    fast = fast.next.next;
  }
  return slow; // slow is at the middle
}

// Reverse a linked list — O(n) time, O(1) space
function reverseList(head) {
  let prev = null, cur = head;
  while (cur) {
    const next = cur.next;
    cur.next = prev;
    prev = cur;
    cur = next;
  }
  return prev;
}`,
  },
], [
  { id: 1, title: "Reverse a Linked List",          difficulty: "Easy",   solved: false, tags: ["Linked List"],           description: "Reverse a singly linked list iteratively and recursively." },
  { id: 2, title: "Detect Cycle in Linked List",    difficulty: "Easy",   solved: false, tags: ["Linked List","Two Pointers"], description: "Determine if a linked list has a cycle using Floyd's algorithm." },
  { id: 3, title: "Find Middle of Linked List",     difficulty: "Easy",   solved: false, tags: ["Linked List","Two Pointers"], description: "Find the middle node of a linked list in one pass." },
  { id: 4, title: "Merge Two Sorted Lists",         difficulty: "Easy",   solved: false, tags: ["Linked List"],           description: "Merge two sorted linked lists into one sorted list." },
  { id: 5, title: "Remove Nth Node From End",       difficulty: "Medium", solved: false, tags: ["Linked List","Two Pointers"], description: "Remove the nth node from the end of the list in one pass." },
  { id: 6, title: "Reorder List",                   difficulty: "Medium", solved: false, tags: ["Linked List"],           description: "Reorder list L0→L1→…→Ln to L0→Ln→L1→Ln-1→…" },
  { id: 7, title: "LRU Cache",                      difficulty: "Hard",   solved: false, tags: ["Linked List","Hash Map"], description: "Implement an LRU cache with O(1) get and put using a doubly linked list and hash map." },
]);

const sqlBasics = makeTopic("sql-basics", "SQL Basics", [
  {
    id: "c1", title: "SELECT, WHERE, ORDER BY",
    explanation: "SQL (Structured Query Language) is used to query relational databases. The SELECT statement retrieves data, WHERE filters rows, ORDER BY sorts results, and LIMIT restricts the number of rows returned. SQL is declarative — you describe what you want, not how to get it.",
    keyPoints: [
      "SELECT col1, col2 FROM table — choose columns",
      "WHERE condition — filter rows before grouping",
      "ORDER BY col ASC/DESC — sort results",
      "LIMIT n OFFSET m — pagination",
      "DISTINCT removes duplicate rows",
    ],
    code: `-- Basic SELECT
SELECT first_name, last_name, salary
FROM employees
WHERE department = 'Engineering'
  AND salary > 70000
ORDER BY salary DESC
LIMIT 10;

-- DISTINCT: unique departments
SELECT DISTINCT department FROM employees;

-- Aliases
SELECT
  first_name AS name,
  salary * 12 AS annual_salary
FROM employees;

-- BETWEEN and IN
SELECT * FROM employees
WHERE salary BETWEEN 50000 AND 90000
  AND department IN ('Engineering', 'Design');

-- LIKE pattern matching
SELECT * FROM employees
WHERE email LIKE '%@company.com';`,
  },
  {
    id: "c2", title: "GROUP BY, HAVING, Aggregate Functions",
    explanation: "Aggregate functions (COUNT, SUM, AVG, MIN, MAX) compute a single value from a set of rows. GROUP BY groups rows sharing a value so aggregates apply per group. HAVING filters groups after aggregation (unlike WHERE which filters rows before).",
    keyPoints: [
      "COUNT(*) counts all rows; COUNT(col) skips NULLs",
      "GROUP BY comes after WHERE, before ORDER BY",
      "HAVING filters groups — use it with aggregate conditions",
      "You can GROUP BY multiple columns",
      "Window functions (ROW_NUMBER, RANK) don't collapse rows",
    ],
    code: `-- Count employees per department
SELECT department, COUNT(*) AS headcount
FROM employees
GROUP BY department
ORDER BY headcount DESC;

-- Average salary per department, only > 75000
SELECT department, AVG(salary) AS avg_salary
FROM employees
GROUP BY department
HAVING AVG(salary) > 75000;

-- Multiple aggregates
SELECT
  department,
  COUNT(*)        AS total,
  MIN(salary)     AS min_sal,
  MAX(salary)     AS max_sal,
  ROUND(AVG(salary), 2) AS avg_sal
FROM employees
GROUP BY department;

-- Find duplicate emails
SELECT email, COUNT(*) AS cnt
FROM users
GROUP BY email
HAVING COUNT(*) > 1;`,
  },
], [
  { id: 1, title: "Select All Employees",           difficulty: "Easy",   solved: true,  tags: ["SELECT"],          description: "Write a query to select all columns from the employees table." },
  { id: 2, title: "Filter by Salary",               difficulty: "Easy",   solved: true,  tags: ["WHERE"],           description: "Find all employees with salary greater than 70000." },
  { id: 3, title: "Order by Hire Date",             difficulty: "Easy",   solved: false, tags: ["ORDER BY"],        description: "List employees ordered by hire_date from most recent to oldest." },
  { id: 4, title: "Count per Department",           difficulty: "Easy",   solved: false, tags: ["GROUP BY","COUNT"], description: "Count the number of employees in each department." },
  { id: 5, title: "Find Duplicate Emails",          difficulty: "Medium", solved: false, tags: ["GROUP BY","HAVING"], description: "Find all email addresses that appear more than once in the users table." },
  { id: 6, title: "Top 3 Salaries per Department",  difficulty: "Hard",   solved: false, tags: ["Window Functions"], description: "For each department, find the top 3 highest-paid employees using ROW_NUMBER()." },
  { id: 7, title: "Second Highest Salary",          difficulty: "Medium", solved: false, tags: ["Subquery"],        description: "Find the second highest salary without using LIMIT/OFFSET." },
]);

export const TOPIC_CONTENT = {
  "arrays":       arrays,
  "linked-list":  linkedList,
  "sql-basics":   sqlBasics,
  "processes":    processes,
  "osi":          osi,
  "oop-basics":   oopBasics,
};
