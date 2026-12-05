export const oopBasics = {
  id: "oop-basics",
  title: "OOP Principles",
  concepts: [
    {
      id: "c1",
      title: "The Four Pillars of OOP",
      explanation: "Object-Oriented Programming organises code around objects that combine data (attributes) and behaviour (methods). The four pillars — Encapsulation, Abstraction, Inheritance, and Polymorphism — guide how objects interact and how code is structured for reuse and maintainability.",
      keyPoints: [
        "Encapsulation: bundle data + methods; hide internal state",
        "Abstraction: expose only what is necessary; hide complexity",
        "Inheritance: child class reuses parent class behaviour",
        "Polymorphism: same interface, different implementations",
      ],
      code: `// JavaScript — all four pillars in one example

// Encapsulation: private fields with #
class BankAccount {
  #balance = 0;                    // private

  constructor(owner) {
    this.owner = owner;            // public
  }

  deposit(amount) {
    if (amount > 0) this.#balance += amount;
  }

  get balance() { return this.#balance; } // controlled access
}

// Inheritance
class SavingsAccount extends BankAccount {
  #interestRate;

  constructor(owner, rate) {
    super(owner);
    this.#interestRate = rate;
  }

  addInterest() {
    this.deposit(this.balance * this.#interestRate);
  }
}

// Polymorphism
class CurrentAccount extends BankAccount {
  withdraw(amount) {
    // different behaviour from SavingsAccount
    console.log(\`Withdrawing \${amount} from current account\`);
  }
}

const acc = new SavingsAccount("Alice", 0.05);
acc.deposit(1000);
acc.addInterest();
console.log(acc.balance); // 1050`,
    },
    {
      id: "c2",
      title: "Encapsulation in Depth",
      explanation: "Encapsulation protects an object's internal state by making fields private and providing public getters/setters. This prevents invalid state and allows the internal implementation to change without breaking external code. Access modifiers (private, protected, public) enforce encapsulation.",
      keyPoints: [
        "Private: accessible only within the class",
        "Protected: accessible within class and subclasses",
        "Public: accessible from anywhere",
        "Getters/setters add validation logic",
        "Reduces coupling between components",
      ],
      code: `# Python encapsulation with properties
class Temperature:
    def __init__(self, celsius=0):
        self._celsius = celsius      # convention: _ = protected

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self._celsius * 9/5 + 32

t = Temperature(25)
print(t.fahrenheit)   # 77.0
t.celsius = -300      # raises ValueError`,
    },
    {
      id: "c3",
      title: "Inheritance & Method Overriding",
      explanation: "Inheritance allows a subclass to inherit attributes and methods from a parent class, promoting code reuse. Method overriding lets a subclass provide its own implementation of a parent method. The super() keyword calls the parent's version. Favour composition over inheritance when the relationship is 'has-a' rather than 'is-a'.",
      keyPoints: [
        "Use inheritance for 'is-a' relationships (Dog is-a Animal)",
        "Use composition for 'has-a' relationships (Car has-a Engine)",
        "super() calls the parent class constructor or method",
        "Abstract classes define a contract subclasses must fulfil",
        "Multiple inheritance can cause the diamond problem",
      ],
      code: `# Python inheritance example
from abc import ABC, abstractmethod

class Shape(ABC):           # Abstract base class
    @abstractmethod
    def area(self): pass

    @abstractmethod
    def perimeter(self): pass

    def describe(self):
        print(f"{type(self).__name__}: area={self.area():.2f}")

class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self):      return 3.14159 * self.r ** 2
    def perimeter(self): return 2 * 3.14159 * self.r

class Rectangle(Shape):
    def __init__(self, w, h): self.w = w; self.h = h
    def area(self):      return self.w * self.h
    def perimeter(self): return 2 * (self.w + self.h)

shapes = [Circle(5), Rectangle(4, 6)]
for s in shapes:
    s.describe()   # Polymorphism — same call, different result`,
    },
  ],
  quiz: [
    {
      id: "q1",
      question: "Which OOP pillar hides the internal implementation details from the user?",
      options: ["Inheritance", "Polymorphism", "Abstraction", "Encapsulation"],
      answer: 2,
      explanation: "Abstraction hides complex implementation details and exposes only the necessary interface. For example, you use a car's steering wheel without knowing the internal mechanics.",
    },
    {
      id: "q2",
      question: "What is method overriding?",
      options: [
        "Defining two methods with the same name but different parameters",
        "A subclass providing its own implementation of a parent class method",
        "Calling a method from a parent class using super()",
        "Making a method private in a subclass",
      ],
      answer: 1,
      explanation: "Method overriding occurs when a subclass defines a method with the same name and signature as a parent class method, replacing the parent's behaviour with its own.",
    },
    {
      id: "q3",
      question: "Which relationship should you use inheritance for?",
      options: ["has-a", "uses-a", "is-a", "contains-a"],
      answer: 2,
      explanation: "Inheritance models 'is-a' relationships (e.g. Dog is-a Animal). For 'has-a' relationships (e.g. Car has-a Engine), composition is preferred as it is more flexible.",
    },
    {
      id: "q4",
      question: "What does the 'super()' keyword do?",
      options: [
        "Creates a new instance of the parent class",
        "Makes a method public",
        "Calls the parent class constructor or method",
        "Prevents a method from being overridden",
      ],
      answer: 2,
      explanation: "super() refers to the parent class and is used to call its constructor or methods from within a subclass, allowing the subclass to extend rather than completely replace the parent behaviour.",
    },
    {
      id: "q5",
      question: "Which access modifier makes a field accessible only within its own class?",
      options: ["public", "protected", "private", "static"],
      answer: 2,
      explanation: "The private access modifier restricts access to within the class itself. Protected allows access in the class and its subclasses. Public allows access from anywhere.",
    },
  ],
  problems: [
    { id: 1, title: "Design a Vehicle Class Hierarchy",   difficulty: "Easy",   solved: false, tags: ["Inheritance"],    description: "Create a Vehicle base class with make, model, speed. Extend it with Car and Motorcycle subclasses, each with unique attributes and an overridden describe() method." },
    { id: 2, title: "Implement a Stack with Encapsulation", difficulty: "Easy", solved: false, tags: ["Encapsulation"],  description: "Build a Stack class with private internal array. Expose only push(), pop(), peek(), and isEmpty() methods. Throw errors on invalid operations." },
    { id: 3, title: "Shape Area Calculator",              difficulty: "Easy",   solved: false, tags: ["Polymorphism"],   description: "Create an abstract Shape class. Implement Circle, Rectangle, and Triangle subclasses. Write a function that accepts any Shape and prints its area." },
    { id: 4, title: "Bank Account System",                difficulty: "Medium", solved: false, tags: ["Encapsulation","Inheritance"], description: "Design BankAccount, SavingsAccount, and CheckingAccount classes. SavingsAccount earns interest; CheckingAccount has an overdraft limit. Use encapsulation for balance." },
    { id: 5, title: "Animal Sound Polymorphism",          difficulty: "Easy",   solved: false, tags: ["Polymorphism"],   description: "Create an Animal base class with a makeSound() method. Subclass Dog, Cat, and Cow each override makeSound(). Iterate an array of Animals and call makeSound() on each." },
    { id: 6, title: "Plugin System with Abstraction",     difficulty: "Hard",   solved: false, tags: ["Abstraction"],    description: "Design an abstract Logger class with log(message) and format(message) methods. Implement ConsoleLogger, FileLogger, and JSONLogger. A service should accept any Logger without knowing its type." },
  ],
};
