# Python for Coding Interviews: Technical Cheat Sheet and Reference Guide

Writing clean, concise, and optimal code under strict interview constraints requires mastering Python's language-specific idioms, data structure operations, and runtime characteristics. This reference guide codifies the core syntax, standard library modules, time complexities, and behavioral quirks essential for technical coding interviews, grounded directly in the provided interview preparation material.

---

## 1. Core Syntax, Dynamic Typing, and Control Flow

Python's concise syntax eliminates boilerplate code such as type declarations, curly braces, and loop headers. Understanding its runtime evaluation model and block scoping ensures rapid, error-free implementation during technical screens.

### 1.1 Variables, Reassignment, and Multiple Assignment

Python is dynamically typed; variable types are evaluated and bound at runtime rather than compiled beforehand. A variable initially assigned to an integer can be immediately reassigned to a string or any other type without type casting.

```python
# Dynamic typing: type determined at runtime
n = 0
n = "abc"

# Multiple assignment in a single line
a, b = 1, "abc"
```

### 1.2 Incrementing and Null Values

Python does not support increment or decrement operators (`++` or `--`), which produce syntax errors in the interpreter. Arithmetic mutation requires explicit addition or augmented assignment. Null values are represented by the singleton `None`, representing the absence of a value.

```python
# Incrementing
n = n + 1
n += 1
# Note: n++ results in a SyntaxError

# Null values
val = 4
val = None  # Reassigning to None (null equivalent)
```

### 1.3 Conditionals and Boolean Operators

Conditional statements do not require parentheses around evaluation clauses. Code blocks are defined strictly through indentation following a colon. Python uses the keyword `elif` instead of `else if`, and logical operators are expressed in plain text (`and`, `or`) rather than symbolic punctuation (`&&`, `||`). When breaking a conditional statement across multiple lines, wrapping parentheses are required to prevent syntax parsing errors.

```python
# Conditionals and logical operators
n = 2
if n > 1 and n < 5:
    n += 1
elif n == 5:
    n -= 1
else:
    n = 0

# Multi-line conditional: parentheses are required
if (n > 1 and
    n < 10):
    n += 1
```

### 1.4 Loops: While and For Constructs

Iterating sequences is handled through `while` loops or `for` loops utilizing `range()`. The `range(start, stop, step)` construct increments implicitly and excludes the terminating boundary (`stop`).

```python
# While loop
n = 0
while n < 5:
    print(n)  # Prints 0, 1, 2, 3, 4
    n += 1

# For loop: iterating from 0 up to, but not including, 5
for i in range(5):
    print(i)  # Prints 0, 1, 2, 3, 4

# For loop: custom range (start=2, stop=6 -> prints 2, 3, 4, 5)
for i in range(2, 6):
    print(i)

# Reverse for loop: decrementing from 5 down to, but not including, 1
for i in range(5, 1, -1):
    print(i)  # Prints 5, 4, 3, 2
```

---

## 2. Arithmetic, Numeric Precision, and Mathematical Quirks

Mathematical operations in Python exhibit specific behaviors regarding division rounding, negative modulo calculations, and arbitrary precision integers that frequently surface in algorithmic challenges.

### 2.1 Division and Rounding Directions

By default, the standard slash division operator `/` performs decimal floating-point division. Double slash `//` performs integer floor division; however, unlike languages such as C++ or Java that round toward zero, Python's integer division rounds down toward negative infinity.

To achieve standard round-towards-zero behavior for negative numbers in interview problems, wrap decimal division within `int()`.

| Expression | Python Result | Standard C++/Java Result | Behavioral Distinction |
| :--- | :--- | :--- | :--- |
| `5 / 2` | `2.5` | `2` | Python uses float division by default. |
| `5 // 2` | `2` | `2` | Integer floor division rounds down. |
| `-3 // 2` | `-2` | `-1` | Python rounds down toward negative infinity (-1.5 → -2). |
| `int(-3 / 2)` | `-1` | `-1` | Truncates decimal, rounding toward zero. |

```python
# Division mechanics
print(5 / 2)       # 2.5 (decimal float division)
print(5 // 2)      # 2 (integer floor division)
print(-3 // 2)     # -2 (rounds down toward -infinity)
print(int(-3 / 2)) # -1 (workaround: rounds toward zero)
```

### 2.2 Modulo Operator with Negative Numbers

Similar to division, Python's modulo operator `%` rounds towards negative infinity. Performing `-10 % 3` evaluates to `2`. When the problem logic requires C-style modulo behavior where the remainder preserves the sign of the dividend, import the `math` module and utilize `math.fmod()`.

```python
import math

print(-10 % 3)            # 2 (Python standard)
print(math.fmod(-10, 3))   # -1.0 (consistent with C++/Java)
```

### 2.3 Mathematical Utilities and Infinite Precision

Python integers feature arbitrary precision and will never overflow even when raised to massive powers (such as $2^{200}$). For tracking minimums or maximums, infinite floating-point boundaries should be used.

```python
import math

# Common mathematical functions
math.floor(3 / 2)   # 1 (rounds explicitly down)
math.ceil(3 / 2)    # 2 (rounds explicitly up)
math.sqrt(9)        # 3.0 (square root)
math.pow(2, 3)      # 8.0 (power: 2^3)

# Extreme bounds for comparison
max_val = float("inf")
min_val = float("-inf")

# Infinite precision: numbers never overflow
large_num = 2**200
print(large_num < float("inf"))  # True
```

---

## 3. Lists: Dynamic Arrays, Stack Patterns, and Slicing

Lists in Python operate as dynamic arrays under the hood. They provide constant time random access, amortized constant time insertions and deletions at the tail, and built-in slicing capabilities.

### 3.1 Stack Operations and Array Mutation

Lists serve natively as stacks using `append()` for push operations and `pop()` for pop operations, both executing in `O(1)` amortized time. Inserting into or deleting from arbitrary positions requires shifting elements and operates in `O(N)` time.

```python
arr = [1, 2, 3]

# Stack operations (amortized O(1))
arr.append(4)       # [1, 2, 3, 4] (push)
arr.append(5)       # [1, 2, 3, 4, 5]
arr.pop()           # Removes and returns 5 -> [1, 2, 3, 4]

# Arbitrary insertion: O(N) time complexity
arr.insert(1, 7)    # Inserts 7 at index 1 -> [1, 7, 2, 3, 4]

# Index access and reassignment: O(1)
arr[0] = 0          # [0, 7, 2, 3, 4]
```

### 3.2 Sizing, Negative Indexing, and Slicing

Dynamic arrays can be pre-allocated to fixed sizes using multiplication. Python permits negative indexing where `-1` directly accesses the terminal element. Slicing creates a sublist using `[start:stop]`, where `stop` is non-inclusive.

```python
# Fixed-size array initialization
arr = [1] * 5       # [1, 1, 1, 1, 1], len = 5

# Negative indexing
arr = [1, 2, 3, 4]
last_elem = arr[-1]    # 4
second_last = arr[-2]  # 3

# Slicing: creates a shallow copy sublist [start:stop]
sub = arr[1:3]         # [2, 3] (indices 1 and 2, excluding 3)
full_copy = arr[0:4]   # [1, 2, 3, 4]
```

### 3.3 Unpacking and Iteration Mechanics

Python supports multi-variable sequence unpacking and provides three primary paradigms for traversing lists: by index, by value, or simultaneously by index and value using `enumerate()`. When walking through multiple lists in parallel, `zip()` bundles them into coordinate pairs.

```python
# Unpacking arrays
a, b, c = [1, 2, 3]

nums = [10, 20, 30]

# 1. Loop by index
for i in range(len(nums)):
    print(nums[i])

# 2. Loop without index (direct value iteration)
for n in nums:
    print(n)

# 3. Loop with index and value simultaneously
for i, n in enumerate(nums):
    print(i, n)

# 4. Simultaneous loop across multiple lists
nums1 = [1, 2, 3]
nums2 = [4, 5, 6]
for n1, n2 in zip(nums1, nums2):
    print(n1, n2)
```

### 3.4 Reversing, In-Place Sorting, and Custom Lambdas

Lists can be reversed in place via `reverse()`. Sorting is executed in-place with `sort()`, which sorts elements in ascending order by default or descending order when configured with `reverse=True`. Custom sort keys are supplied using anonymous `lambda` functions.

```python
nums = [5, 2, 8, 1]

# Reversing in-place
nums.reverse()  # [1, 8, 2, 5]

# Default sorting (ascending)
nums.sort()     # [1, 2, 5, 8]

# Reverse sorting (descending)
nums.sort(reverse=True)  # [8, 5, 2, 1]

# Custom sorting using lambda key (e.g., sort strings by length)
words = ["bob", "alice", "jane", "doe"]
words.sort(key=lambda x: len(x))
# Result: ["bob", "doe", "jane", "alice"]
```

### 3.5 List Comprehension and Matrix Initialization Pitfalls

List comprehensions provide a concise syntax for generating transformed sequences. When constructing 2D grids (matrices), utilizing nested multiplication creates shared row references; modifying one row inadvertently alters every row. Correct matrix initialization requires generating separate row instances inside a list comprehension.

```python
# 1D List Comprehension
squares = [i * i for i in range(5)]  # [0, 1, 4, 9, 16]

# CORRECT 2D Grid Construction (4x4 matrix initialized to 0)
grid = [[0] * 4 for i in range(4)]
grid[0][0] = 1  # Only modifies row 0, col 0

# DANGEROUS PITFALL: Multiplication of row lists
bad_grid = [[0] * 4] * 4
bad_grid[0][0] = 1  # Modifies index 0 across ALL four rows!
```

---

## 4. Strings: Immutability, Conversion, and Delimiters

Strings in Python behave identically to arrays regarding indexing and slicing, but differ fundamentally in mutability. Strings are completely immutable; any modification, concatenation, or slicing operation generates a brand-new string object in memory, costing `O(N)` runtime.

### 4.1 Type Casting and String Assembly

Converting between strings and numeric values is achieved via `int()` and `str()`. Individual character ASCII ordinals are retrieved using `ord()`. To assemble multiple string tokens efficiently without incurring quadratic concatenation overhead, use the `join()` method with a chosen delimiter.

```python
s = "abc"

# Immutability: s[0] = 'z' raises TypeError
# Modification creates a new string: O(N) runtime
s += "def"  # Creates new string "abcdef"

# Type conversions
num = int("123")      # String to integer: 123
text = str(123)       # Integer to string: "123"

# ASCII ordinal values
ascii_a = ord('a')    # 97
ascii_b = ord('b')    # 98

# Joining string sequences with delimiters
strings = ["ab", "cd", "ef"]
combined_empty = "".join(strings)   # "abcdef"
combined_space = " ".join(strings)  # "ab cd ef"
```

---

## 5. Double-Ended Queues: `collections.deque`

While standard Python lists function efficiently as stacks, using them as first-in, first-out (FIFO) queues via `list.pop(0)` incurs an unacceptable `O(N)` time penalty due to array element shifting. Double-ended queues (`deque`) from the `collections` module provide true `O(1)` amortized push and pop operations from both ends.

```python
from collections import deque

queue = deque()

# Pushing elements
queue.append(1)       # Push to right (tail)
queue.append(2)       # Push to right -> deque([1, 2])
queue.appendleft(0)   # Push to left (head) -> deque([0, 1, 2])

# Popping elements in O(1) time
left_val = queue.popleft()  # Removes 0 from left -> deque([1, 2])
right_val = queue.pop()     # Removes 2 from right -> deque([1])
```

---

## 6. Hash Sets and Hash Maps: Constant Time Lookups

Hash-based collections represent the backbone of algorithmic problem-solving. Hash sets prevent duplicate values, while hash maps (dictionaries) maintain key-to-value associations. Both offer average `O(1)` search, insertion, and deletion complexity.

### 6.1 Hash Sets (`set`)

Sets are declared using `set()` or set comprehension. Membership testing is executed directly with the `in` operator.

```python
my_set = set()

# Insertion and membership: O(1)
my_set.add(1)
my_set.add(2)
print(1 in my_set)  # True
print(3 in my_set)  # False

# Removal and size
my_set.remove(1)
print(len(my_set))  # 1

# Initialization from a list
nums_set = set([1, 2, 3, 2, 1])  # {1, 2, 3}

# Set comprehension
comp_set = {i for i in range(5)}  # {0, 1, 2, 3, 4}
```

### 6.2 Hash Maps / Dictionaries (`dict`)

Dictionaries map unique keys to values. Entries can be accessed, updated, or removed using bracket notation or `pop()`. Dictionaries can be created via literal mapping or dictionary comprehension, which is especially useful when establishing graph adjacency lists.

```python
my_map = {}

# Insertion, updating, and search: O(1)
my_map["alice"] = 88
my_map["bob"] = 77
my_map["alice"] = 80  # Updates value for "alice"

print(len(my_map))        # 2
print("alice" in my_map)  # True (checks key existence)

# Removing entries
my_map.pop("alice")    # Removes "alice" and returns 80

# Dict comprehension: mapping vertex to initial state / adjacency
adj = {i: 2 * i for i in range(3)}  # {0: 0, 1: 2, 2: 4}

# Iteration patterns
scores = {"alice": 90, "bob": 85}

# 1. Iterate over keys
for key in scores:
    print(key, scores[key])

# 2. Iterate directly over values
for val in scores.values():
    print(val)

# 3. Iterate over key-value pairs (items unpacking)
for key, val in scores.items():
    print(key, val)
```

---

## 7. Tuples: Immutable Sequences as Hashable Composite Keys

Tuples are initialized with parentheses `()` and represent fixed, immutable sequences. Because Python lists are mutable, they cannot be hashed or used as keys in dictionaries or elements in sets. Tuples resolve this constraint: any immutable pair or coordinate grouping can serve as a hashable dictionary key or set entry.

```python
# Initializing a tuple
tup = (1, 2)

# Immutability: tup[0] = 5 raises TypeError

# Using tuples as hashable dictionary keys (e.g., grid coordinates)
coord_map = {}
coord_map[(0, 1)] = "visited"
coord_map[(2, 3)] = "target"

# Using tuples in hash sets
visited_nodes = set()
visited_nodes.add((1, 2))
print((1, 2) in visited_nodes)  # True
```

---

## 8. Priority Queues and Heaps: `heapq`

Python provides heap capabilities via the `heapq` module. Under the hood, heaps are represented as standard lists, with binary heap properties maintained through module functions.

### 8.1 Min-Heap Default Behavior

By default, Python heaps are min-heaps. The smallest element is always maintained at index `0`. Elements are inserted via `heappush()` and extracted via `heappop()` in `O(log N)` time. Existing unsorted lists can be transformed into valid heaps in linear `O(N)` time via `heapify()`.

```python
import heapq

min_heap = []

# Pushing elements: O(log N)
heapq.heappush(min_heap, 3)
heapq.heappush(min_heap, 2)
heapq.heappush(min_heap, 4)

# Minimum element is always at index 0: O(1)
print(min_heap[0])  # 2

# Popping minimum elements in ascending order: O(log N)
while len(min_heap) > 0:
    print(heapq.heappop(min_heap))  # Prints 2, 3, 4

# Linear time heap construction: O(N)
arr = [5, 4, 3, 1, 2]
heapq.heapify(arr)
print(heapq.heappop(arr))  # 1
```

### 8.2 Implementing Max-Heaps via Sign Negation

Python does not provide an explicit max-heap class in `heapq`. To simulate a max-heap, multiply values by `-1` prior to pushing, and invert them back by multiplying by `-1` upon extraction.

```python
import heapq

max_heap = []

# Push values multiplied by -1
heapq.heappush(max_heap, -1 * 3)
heapq.heappush(max_heap, -1 * 2)
heapq.heappush(max_heap, -1 * 4)

# Maximum value is at index 0 (negated)
max_val = -1 * max_heap[0]  # 4

# Pop maximum values in descending order
while len(max_heap) > 0:
    val = -1 * heapq.heappop(max_heap)
    print(val)  # Prints 4, 3, 2
```

---

## 9. Functions, Nested Helpers, and Variable Scoping

Functions are declared with `def`. In algorithmic coding interviews, nesting helper functions inside an outer solution function is an established pattern that eliminates the need to pass shared state across recursive calls.

### 9.1 Lexical Scoping in Nested Functions

Inner helper functions automatically inherit read-access to all variables defined within their outer enclosing scope. This simplifies Depth-First Search (DFS) and recursive graph traversals.

```python
def outer_solution(a, b):
    c = "shared_context"
    
    def helper():
        # Directly accesses outer parameters and variables
        return f"{a} {b} {c}"
        
    return helper()

print(outer_solution("hello", "world"))  # "hello world shared_context"
```

### 9.2 Modifying Objects vs. Reassigning Values (`nonlocal`)

When modifying a mutable object (such as appending to a list or altering a dictionary entry), the inner function mutates the object directly without special syntax.

However, reassigning a primitive variable (such as an integer counter or flag) inside an inner function creates a local variable within that inner function's scope instead of updating the outer variable. To rebind an outer variable from within an inner scope, you must declare it with the `nonlocal` keyword.

```python
def double_values(arr, val):
    # Modifying mutable objects vs reassigning primitives
    def helper():
        # Mutating an outer collection works directly:
        for i in range(len(arr)):
            arr[i] *= 2
            
        # Reassigning a primitive requires 'nonlocal':
        nonlocal val
        val *= 2
        
    helper()
    return arr, val

nums = [1, 2]
count = 5
print(double_values(nums, count))  # ([2, 4], 10)
```

---

## 10. Object-Oriented Programming and Class Design

Class definitions are concise. The constructor method is named `__init__`. Every instance method explicitly takes `self` as its initial parameter to access member variables and invoke sibling methods.

```python
class ArrayWrapper:
    def __init__(self, nums):
        # Initializing instance member variables
        self.nums = nums
        self.size = len(nums)
        
    def get_length(self):
        # Accessing member variable via self
        return self.size
        
    def get_double_length(self):
        # Calling sibling method via self
        return 2 * self.get_length()

obj = ArrayWrapper([10, 20, 30])
print(obj.get_length())         # 3
print(obj.get_double_length())  # 6
```

---

## 11. Common Interview Traps and Anti-Patterns

A quick reference summary of behavioral differences and common interview pitfalls identified across Python operations:

| Feature / Operation | Common Mistake | Correct Pattern | Operational Impact |
| :--- | :--- | :--- | :--- |
| **Increment** | Writing `i++` | `i += 1` | `i++` produces an immediate `SyntaxError`. |
| **Negative Division** | Expecting `-3 // 2` to be `-1` | `int(-3 / 2)` | `//` rounds down to `-2`; `int()` truncates toward zero. |
| **Negative Modulo** | Assuming `-10 % 3 == -1` | `math.fmod(-10, 3)` | Standard `%` returns `2`; `fmod` gives `-1.0`. |
| **2D Matrix Init** | `[[0] * col] * row` | `[[0] * col for _ in range(row)]` | Multiplying outer list creates duplicate references to a single row. |
| **Queue Operations** | Using `list.pop(0)` | `deque.popleft()` | `list.pop(0)` is `O(N)` due to memory shifting; `deque` is `O(1)`. |
| **String Mutability** | Mutating characters: `s[0] = 'a'` | Slicing / building new string / `"".join()` | Strings are immutable; mutation raises `TypeError`. |
| **Composite Keys** | Using lists as map/set keys | Use immutable tuples: `(r, c)` | Unhashable list raises `TypeError: unhashable type`. |
| **Max Heap** | Expecting built-in max-heap | Push negated values: `-val` | `heapq` only implements min-heap by default. |
| **Nested Function Reassignment** | Reassigning outer `int` inside helper | Declare variable `nonlocal` | Without `nonlocal`, reassigning creates an unbound local variable. |
