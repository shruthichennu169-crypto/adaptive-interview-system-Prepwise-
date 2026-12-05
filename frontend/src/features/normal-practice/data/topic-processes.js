export const processes = {
  id: "processes",
  title: "Processes & Threads",
  concepts: [
    {
      id: "c1",
      title: "What is a Process?",
      explanation: "A process is an instance of a program in execution. The OS gives each process its own virtual address space, file handles, and system resources. A process has five states: New, Ready, Running, Waiting, and Terminated. The OS uses a Process Control Block (PCB) to store all metadata about a process.",
      keyPoints: [
        "Process = program in execution with its own memory space",
        "PCB stores: PID, state, program counter, registers, memory maps",
        "Context switch: saving/restoring PCB when switching processes",
        "Processes are isolated — one crash doesn't affect others",
        "Inter-Process Communication (IPC): pipes, sockets, shared memory",
      ],
      code: `# Python: creating a child process with fork
import os

pid = os.fork()

if pid == 0:
    # Child process
    print(f"Child PID: {os.getpid()}, Parent: {os.getppid()}")
    os._exit(0)
else:
    # Parent process
    print(f"Parent PID: {os.getpid()}, Child: {pid}")
    os.wait()  # wait for child to finish

# Using multiprocessing module (cross-platform)
from multiprocessing import Process

def worker(name):
    print(f"Worker {name} running, PID={os.getpid()}")

p = Process(target=worker, args=("A",))
p.start()
p.join()  # wait for process to complete`,
    },
    {
      id: "c2",
      title: "Threads vs Processes",
      explanation: "A thread is the smallest unit of CPU execution within a process. Threads share the same memory space (heap, code, data) but each has its own stack and registers. This makes thread creation faster and communication easier, but introduces race conditions. Processes are isolated and safer but heavier.",
      keyPoints: [
        "Threads share heap memory; processes do not",
        "Thread creation is ~10x faster than process creation",
        "Threads communicate via shared memory; processes via IPC",
        "Race condition: two threads modify shared data simultaneously",
        "Use threads for I/O-bound tasks; processes for CPU-bound tasks",
      ],
      code: `// JavaScript: Web Workers (browser threads)
// main.js
const worker = new Worker('worker.js');
worker.postMessage({ data: [1,2,3,4,5] });
worker.onmessage = (e) => console.log('Result:', e.data);

// worker.js
onmessage = (e) => {
  const sum = e.data.data.reduce((a, b) => a + b, 0);
  postMessage(sum);
};

# Python threading example
import threading

counter = 0
lock = threading.Lock()

def increment():
    global counter
    for _ in range(100000):
        with lock:          # prevent race condition
            counter += 1

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)
t1.start(); t2.start()
t1.join();  t2.join()
print(counter)  # 200000 (correct with lock)`,
    },
    {
      id: "c3",
      title: "Process States & Scheduling",
      explanation: "A process moves through states managed by the OS scheduler. The scheduler decides which Ready process gets the CPU next. Key scheduling algorithms include FCFS, SJF, Round Robin, and Priority Scheduling. The goal is to maximize CPU utilization and minimize waiting time.",
      keyPoints: [
        "States: New → Ready → Running → Waiting → Terminated",
        "Scheduler picks from the Ready queue",
        "Preemptive: OS can interrupt a running process",
        "Non-preemptive: process runs until it blocks or finishes",
        "Burst time: CPU time needed; Arrival time: when process enters",
      ],
      code: `# Simulate Round Robin scheduling
def round_robin(processes, quantum):
    """
    processes: list of (pid, burst_time)
    quantum: time slice per process
    """
    queue = [(pid, bt) for pid, bt in processes]
    time = 0
    order = []

    while queue:
        pid, burst = queue.pop(0)
        if burst <= quantum:
            time += burst
            order.append((pid, time))
        else:
            time += quantum
            queue.append((pid, burst - quantum))
            order.append((pid, f"preempted at {time}"))

    return order

procs = [("P1", 10), ("P2", 4), ("P3", 6)]
print(round_robin(procs, quantum=4))
# P1 runs 4, P2 runs 4 (done), P3 runs 4 (done), P1 runs 6 (done)`,
    },
  ],
  quiz: [
    {
      id: "q1",
      question: "Which data structure does the OS use to store all information about a process?",
      options: ["Page Table", "Process Control Block (PCB)", "File Descriptor Table", "Interrupt Vector"],
      answer: 1,
      explanation: "The PCB (Process Control Block) stores the PID, state, program counter, CPU registers, memory maps, and I/O information for each process.",
    },
    {
      id: "q2",
      question: "What is a race condition?",
      options: [
        "When two processes compete for CPU time",
        "When two threads access shared data concurrently and the result depends on execution order",
        "When a process runs out of memory",
        "When the CPU scheduler preempts a process",
      ],
      answer: 1,
      explanation: "A race condition occurs when two or more threads read and write shared data concurrently, and the final result depends on the non-deterministic order of execution.",
    },
    {
      id: "q3",
      question: "Which scheduling algorithm can cause starvation?",
      options: ["Round Robin", "FCFS", "Priority Scheduling", "Multilevel Queue"],
      answer: 2,
      explanation: "Priority Scheduling can starve low-priority processes if high-priority processes keep arriving. The solution is aging — gradually increasing the priority of waiting processes.",
    },
    {
      id: "q4",
      question: "Threads within the same process share which of the following?",
      options: ["Stack", "Registers", "Heap memory", "Program Counter"],
      answer: 2,
      explanation: "Threads share the heap (and code/data segments) of their parent process. Each thread has its own stack, registers, and program counter.",
    },
    {
      id: "q5",
      question: "What happens during a context switch?",
      options: [
        "The CPU executes two processes simultaneously",
        "The OS saves the current process PCB and loads the next process PCB",
        "The process is terminated and restarted",
        "Memory is reallocated to the new process",
      ],
      answer: 1,
      explanation: "During a context switch the OS saves the state (registers, PC, memory maps) of the current process into its PCB, then loads the saved state of the next process from its PCB.",
    },
  ],
  problems: [
    { id: 1,  title: "Calculate Average Waiting Time (FCFS)",   difficulty: "Easy",   solved: false, tags: ["Scheduling"], description: "Given arrival and burst times of n processes, calculate the average waiting time using First Come First Serve scheduling." },
    { id: 2,  title: "Round Robin Simulation",                  difficulty: "Medium", solved: false, tags: ["Scheduling"], description: "Simulate Round Robin scheduling with a given time quantum. Output the completion time and turnaround time for each process." },
    { id: 3,  title: "Shortest Job First (Non-Preemptive)",     difficulty: "Medium", solved: false, tags: ["Scheduling"], description: "Implement SJF non-preemptive scheduling. Calculate waiting time and turnaround time for each process." },
    { id: 4,  title: "Priority Scheduling with Aging",          difficulty: "Hard",   solved: false, tags: ["Scheduling"], description: "Implement priority scheduling with aging to prevent starvation. Increase priority of waiting processes every 5 time units." },
    { id: 5,  title: "Detect Race Condition Scenario",          difficulty: "Easy",   solved: false, tags: ["Threads"],    description: "Given a sequence of thread operations on a shared variable, determine if a race condition can occur." },
    { id: 6,  title: "Producer-Consumer Problem",               difficulty: "Hard",   solved: false, tags: ["Threads","Sync"], description: "Implement the producer-consumer problem using semaphores. Producers add items to a bounded buffer; consumers remove them." },
  ],
};
