# Programming 1 Lecture 
## Le Notes

---

## Table of Contents
1. Introduction to Programming
2. Variables and Data Types
3. Input and Output
4. Operators
5. Conditional Statements
6. Loops
7. Strings
8. Lists/Arrays
9. Functions
10. Algorithm Design
11. Common Patterns and Techniques
12. Debugging and Problem-Solving

---

# 1. Introduction to Programming

## What is Programming?
Programming is the process of creating a set of instructions that tell a computer how to perform a task. Think of it as writing a recipe - you provide step-by-step instructions that must be followed in order.

## What is an Algorithm?
An **algorithm** is a finite sequence of well-defined instructions to solve a problem or perform a computation.

**Properties of a good algorithm:**
- **Input**: Zero or more inputs
- **Output**: At least one output
- **Definiteness**: Each step is clear and unambiguous
- **Finiteness**: Algorithm terminates after finite steps
- **Effectiveness**: Steps are basic enough to be executed

**Example Algorithm - Making Tea:**
```
1. Boil water
2. Put tea bag in cup
3. Pour hot water into cup
4. Wait 3 minutes
5. Remove tea bag
6. Add sugar/milk (optional)
7. Stir and enjoy
```

## Pseudocode
Pseudocode is a way to plan your code using plain language mixed with programming structures.

**Example - Find Maximum of Two Numbers:**
```
INPUT num1, num2
IF num1 > num2 THEN
    max = num1
ELSE
    max = num2
END IF
OUTPUT max
```

---

# 2. Variables and Data Types

## What is a Variable?
A variable is a named storage location in memory that holds a value. Think of it as a labeled box where you can store information.

```python
age = 25          # Variable 'age' stores integer 25
name = "Alice"    # Variable 'name' stores string "Alice"
```

## Variable Naming Rules
- Must start with letter or underscore
- Can contain letters, numbers, underscores
- Case-sensitive (`age` ≠ `Age`)
- Cannot use reserved keywords (`if`, `while`, `for`, etc.)
- Should be descriptive

**Good names:** `student_count`, `total_price`, `is_valid`
**Bad names:** `x`, `temp`, `asdf`, `a1`

## Data Types

### 1. Integer (int)
Whole numbers without decimal points
```python
count = 10
temperature = -5
year = 2024
```

### 2. Float (float)
Numbers with decimal points
```python
price = 19.99
temperature = 98.6
pi = 3.14159
```

### 3. String (str)
Text data enclosed in quotes
```python
name = "John"
message = 'Hello, World!'
address = "123 Main St"
```

### 4. Boolean (bool)
True or False values
```python
is_student = True
has_license = False
is_raining = True
```

## Type Conversion (Casting)
Converting one data type to another:
```python
# String to Integer
age = int("25")          # age = 25

# Integer to String
text = str(100)          # text = "100"

# String to Float
price = float("19.99")   # price = 19.99

# Float to Integer (truncates decimal)
whole = int(19.99)       # whole = 19
```

---

# 3. Input and Output

## Output - Displaying Information
```python
# Basic print
print("Hello, World!")

# Print multiple items
print("Name:", "Alice", "Age:", 25)

# Print with formatting
name = "Bob"
age = 30
print(f"My name is {name} and I am {age} years old")

# Print without newline
print("Loading", end="...")
print("Done!")  # Output: Loading...Done!
```

## Input - Getting User Data
```python
# Basic input (returns string)
name = input("Enter your name: ")

# Input with type conversion
age = int(input("Enter your age: "))
price = float(input("Enter price: "))

# Input multiple values on one line
values = input("Enter three numbers: ").split()
a = int(values[0])
b = int(values[1])
c = int(values[2])

# Or more concisely:
a, b, c = map(int, input().split())
```

---

# 4. Operators

## Arithmetic Operators
```python
a = 10
b = 3

print(a + b)   # Addition: 13
print(a - b)   # Subtraction: 7
print(a * b)   # Multiplication: 30
print(a / b)   # Division: 3.333...
print(a // b)  # Floor Division: 3
print(a % b)   # Modulus (remainder): 1
print(a ** b)  # Exponentiation: 1000
```

**Modulus (%) Applications:**
- Check if even/odd: `num % 2 == 0`
- Get last digit: `num % 10`
- Check divisibility: `num % 5 == 0`

## Comparison Operators
```python
x = 5
y = 10

x == y    # Equal to: False
x != y    # Not equal to: True
x > y     # Greater than: False
x < y     # Less than: True
x >= y    # Greater than or equal: False
x <= y    # Less than or equal: True
```

## Logical Operators
```python
a = True
b = False

a and b   # AND: False (both must be True)
a or b    # OR: True (at least one is True)
not a     # NOT: False (inverts the value)

# Practical example
age = 20
has_id = True
can_enter = age >= 18 and has_id  # True
```

## Assignment Operators
```python
x = 10       # Basic assignment
x += 5       # x = x + 5  → 15
x -= 3       # x = x - 3  → 12
x *= 2       # x = x * 2  → 24
x //= 4      # x = x // 4 → 6
x %= 5       # x = x % 5  → 1
```

## Operator Precedence (Order of Operations)
1. Parentheses `()`
2. Exponentiation `**`
3. Multiplication, Division, Modulus `*`, `/`, `//`, `%`
4. Addition, Subtraction `+`, `-`
5. Comparison `<`, `>`, `<=`, `>=`, `==`, `!=`
6. Logical NOT `not`
7. Logical AND `and`
8. Logical OR `or`

```python
result = 2 + 3 * 4      # 14 (not 20)
result = (2 + 3) * 4    # 20
```

---

# 5. Conditional Statements

## If Statement
Execute code only if condition is true
```python
age = 18
if age >= 18:
    print("You are an adult")
```

## If-Else Statement
Choose between two options
```python
temperature = 30
if temperature > 25:
    print("It's hot!")
else:
    print("It's cold!")
```

## If-Elif-Else Statement
Choose between multiple options
```python
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Your grade is: {grade}")
```

## Nested Conditionals
Conditionals inside conditionals
```python
age = 20
has_ticket = True

if age >= 18:
    if has_ticket:
        print("You can enter the concert")
    else:
        print("You need a ticket")
else:
    print("You're too young")
```

## Conditional (Ternary) Operator
Shorthand for simple if-else
```python
age = 20
status = "adult" if age >= 18 else "minor"

# Equivalent to:
if age >= 18:
    status = "adult"
else:
    status = "minor"
```

---

# 6. Loops

## While Loop
Repeat while condition is true
```python
# Count from 1 to 5
count = 1
while count <= 5:
    print(count)
    count += 1

# Sum of numbers
total = 0
num = int(input("Enter number (0 to stop): "))
while num != 0:
    total += num
    num = int(input("Enter number (0 to stop): "))
print(f"Total: {total}")
```

## For Loop
Repeat for a specific number of times
```python
# Loop through range
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):     # 1, 2, 3, 4, 5
    print(i)

for i in range(0, 10, 2): # 0, 2, 4, 6, 8
    print(i)

# Loop through string
word = "hello"
for char in word:
    print(char)

# Loop through list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
```

## Loop Control Statements

### Break - Exit loop immediately
```python
for i in range(10):
    if i == 5:
        break  # Stop when i is 5
    print(i)  # Output: 0 1 2 3 4
```

### Continue - Skip to next iteration
```python
for i in range(5):
    if i == 2:
        continue  # Skip when i is 2
    print(i)  # Output: 0 1 3 4
```

### Pass - Placeholder (do nothing)
```python
for i in range(5):
    if i == 2:
        pass  # Do nothing, just continue
    print(i)  # Output: 0 1 2 3 4
```

## Nested Loops
Loops inside loops
```python
# Multiplication table
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i*j}")
    print()  # Blank line after each row

# Pattern printing
for i in range(5):
    for j in range(i + 1):
        print("*", end="")
    print()
# Output:
# *
# **
# ***
# ****
# *****
```

## Infinite Loops
Be careful! These never end.
```python
# Intentional infinite loop (with break)
while True:
    choice = input("Continue? (yes/no): ")
    if choice == "no":
        break

# Accidental infinite loop (BUG!)
count = 1
while count <= 5:
    print(count)
    # Forgot to increment count! Loop runs forever
```

---

# 7. Strings

## String Basics
```python
# Creating strings
text1 = "Hello"
text2 = 'World'
text3 = """Multiple
line
string"""

# String concatenation
full = text1 + " " + text2  # "Hello World"

# String repetition
laugh = "ha" * 3  # "hahaha"
```

## String Indexing
```python
word = "Python"
#       012345  (positive indices)
#      -6-5-4-3-2-1  (negative indices)

print(word[0])    # 'P' (first character)
print(word[5])    # 'n' (last character)
print(word[-1])   # 'n' (last character)
print(word[-2])   # 'o' (second to last)
```

## String Slicing
```python
text = "Programming"

print(text[0:4])    # "Prog" (index 0 to 3)
print(text[3:7])    # "gram" (index 3 to 6)
print(text[:4])     # "Prog" (start to 3)
print(text[4:])     # "ramming" (4 to end)
print(text[-4:])    # "ming" (last 4 chars)
print(text[::2])    # "Pormmn" (every 2nd char)
print(text[::-1])   # "gnimmargorP" (reversed)
```

## String Methods
```python
text = "Hello World"

# Case conversion
print(text.upper())      # "HELLO WORLD"
print(text.lower())      # "hello world"
print(text.title())      # "Hello World"
print(text.swapcase())   # "hELLO wORLD"

# Checking content
print(text.isalpha())    # False (has space)
print(text.isdigit())    # False
print(text.isalnum())    # False
print(text.isspace())    # False
print("123".isdigit())   # True

# Searching
print(text.find("World"))     # 6 (index)
print(text.find("xyz"))       # -1 (not found)
print(text.count("l"))        # 3
print(text.startswith("He"))  # True
print(text.endswith("ld"))    # True

# Replacing
print(text.replace("World", "Python"))  # "Hello Python"

# Splitting
words = text.split()     # ["Hello", "World"]
parts = "a,b,c".split(",")  # ["a", "b", "c"]

# Joining
words = ["Hello", "World"]
sentence = " ".join(words)  # "Hello World"

# Stripping whitespace
text = "  hello  "
print(text.strip())   # "hello"
print(text.lstrip())  # "hello  "
print(text.rstrip())  # "  hello"
```

## String Formatting
```python
name = "Alice"
age = 25

# f-strings (Python 3.6+)
print(f"My name is {name} and I am {age}")

# format() method
print("My name is {} and I am {}".format(name, age))

# Old style
print("My name is %s and I am %d" % (name, age))

# Formatting numbers
pi = 3.14159
print(f"Pi is approximately {pi:.2f}")  # "Pi is approximately 3.14"
```

## Character Operations
```python
# Get ASCII value
print(ord('A'))    # 65
print(ord('a'))    # 97

# Get character from ASCII
print(chr(65))     # 'A'
print(chr(97))     # 'a'

# Check if character is vowel
char = 'e'
if char in "aeiouAEIOU":
    print("Vowel")
else:
    print("Consonant")
```

---

# 8. Lists/Arrays

## Creating Lists
```python
# Empty list
numbers = []

# List with values
fruits = ["apple", "banana", "cherry"]
mixed = [1, "hello", 3.14, True]

# Using list() constructor
nums = list(range(5))  # [0, 1, 2, 3, 4]
```

## Accessing List Elements
```python
fruits = ["apple", "banana", "cherry", "date"]

print(fruits[0])     # "apple"
print(fruits[-1])    # "date"
print(fruits[1:3])   # ["banana", "cherry"]
```

## Modifying Lists
```python
numbers = [1, 2, 3, 4, 5]

# Change element
numbers[0] = 10       # [10, 2, 3, 4, 5]

# Add elements
numbers.append(6)     # [10, 2, 3, 4, 5, 6]
numbers.insert(0, 0)  # [0, 10, 2, 3, 4, 5, 6]
numbers.extend([7, 8]) # [0, 10, 2, 3, 4, 5, 6, 7, 8]

# Remove elements
numbers.remove(10)    # Remove first occurrence of 10
popped = numbers.pop()  # Remove and return last element
popped = numbers.pop(0) # Remove and return element at index 0
numbers.clear()       # Remove all elements
```

## List Operations
```python
list1 = [1, 2, 3]
list2 = [4, 5, 6]

# Concatenation
combined = list1 + list2  # [1, 2, 3, 4, 5, 6]

# Repetition
repeated = list1 * 3  # [1, 2, 3, 1, 2, 3, 1, 2, 3]

# Membership
print(2 in list1)     # True
print(10 in list1)    # False

# Length
print(len(list1))     # 3
```

## List Methods
```python
numbers = [3, 1, 4, 1, 5, 9, 2, 6]

# Sorting
numbers.sort()              # [1, 1, 2, 3, 4, 5, 6, 9]
numbers.sort(reverse=True)  # [9, 6, 5, 4, 3, 2, 1, 1]
sorted_nums = sorted(numbers)  # Returns new sorted list

# Reversing
numbers.reverse()  # Reverse in place
reversed_nums = numbers[::-1]  # New reversed list

# Finding
print(numbers.index(5))    # Index of first 5
print(numbers.count(1))    # Count occurrences of 1

# Min, Max, Sum
print(min(numbers))   # Smallest element
print(max(numbers))   # Largest element
print(sum(numbers))   # Sum of all elements
```

## Iterating Through Lists
```python
fruits = ["apple", "banana", "cherry"]

# Basic iteration
for fruit in fruits:
    print(fruit)

# With index
for i in range(len(fruits)):
    print(f"{i}: {fruits[i]}")

# Using enumerate
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")
```

## List Comprehension
Create lists in a concise way
```python
# Create list of squares
squares = [x**2 for x in range(10)]
# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# Filter even numbers
evens = [x for x in range(20) if x % 2 == 0]
# [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# Transform strings
words = ["hello", "world"]
upper_words = [w.upper() for w in words]
# ["HELLO", "WORLD"]
```

## 2D Lists (Matrices)
```python
# Creating 2D list
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Accessing elements
print(matrix[0][0])  # 1 (row 0, col 0)
print(matrix[1][2])  # 6 (row 1, col 2)

# Iterating through 2D list
for row in matrix:
    for element in row:
        print(element, end=" ")
    print()

# Create 2D list with loops
rows = 3
cols = 4
matrix = []
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(0)
    matrix.append(row)
```

---

# 9. Functions

## Defining Functions
```python
# Basic function
def greet():
    print("Hello, World!")

greet()  # Call the function

# Function with parameters
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Alice")

# Function with multiple parameters
def add(a, b):
    result = a + b
    print(f"{a} + {b} = {result}")

add(5, 3)
```

## Return Statement
```python
# Function that returns value
def add(a, b):
    return a + b

result = add(5, 3)
print(result)  # 8

# Multiple return values
def get_min_max(numbers):
    return min(numbers), max(numbers)

minimum, maximum = get_min_max([1, 5, 3, 9, 2])
print(f"Min: {minimum}, Max: {maximum}")

# Early return
def is_even(num):
    if num % 2 == 0:
        return True
    return False
```

## Default Parameters
```python
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Alice")              # Hello, Alice!
greet("Bob", "Hi")          # Hi, Bob!
greet("Charlie", "Hey")     # Hey, Charlie!
```

## Variable Scope
```python
# Global variable
global_var = 10

def my_function():
    # Local variable
    local_var = 20
    print(global_var)   # Can access global
    print(local_var)

my_function()
# print(local_var)  # ERROR! local_var not accessible here

# Modifying global variable
count = 0

def increment():
    global count
    count += 1

increment()
print(count)  # 1
```

## Common Function Patterns
```python
# Check if prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Factorial
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

# Find maximum in list
def find_max(numbers):
    if len(numbers) == 0:
        return None
    max_val = numbers[0]
    for num in numbers:
        if num > max_val:
            max_val = num
    return max_val
```

---

# 10. Algorithm Design

## Problem-Solving Steps
1. **Understand the problem** - Read carefully, identify inputs/outputs
2. **Plan the solution** - Write pseudocode or draw flowchart
3. **Implement** - Write actual code
4. **Test** - Use sample inputs
5. **Debug** - Fix errors
6. **Optimize** - Improve efficiency if needed

## Common Algorithm Patterns

### 1. Counting Pattern
```python
# Count occurrences
text = "hello world"
count = 0
for char in text:
    if char == 'l':
        count += 1
print(count)  # 3

# Count with dictionary
word = "programming"
char_count = {}
for char in word:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1
```

### 2. Accumulation Pattern
```python
# Sum of list
numbers = [1, 2, 3, 4, 5]
total = 0
for num in numbers:
    total += num
print(total)  # 15

# Product of list
numbers = [2, 3, 4]
product = 1
for num in numbers:
    product *= num
print(product)  # 24
```

### 3. Finding Pattern
```python
# Find maximum
numbers = [3, 7, 2, 9, 1]
max_num = numbers[0]
for num in numbers:
    if num > max_num:
        max_num = num
print(max_num)  # 9

# Find first occurrence
numbers = [1, 5, 3, 7, 5, 9]
target = 5
index = -1
for i in range(len(numbers)):
    if numbers[i] == target:
        index = i
        break
print(index)  # 1
```

### 4. Filtering Pattern
```python
# Filter even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
evens = []
for num in numbers:
    if num % 2 == 0:
        evens.append(num)
print(evens)  # [2, 4, 6, 8]

# Filter by condition
words = ["hello", "world", "python", "code"]
long_words = []
for word in words:
    if len(word) > 4:
        long_words.append(word)
print(long_words)  # ["hello", "world", "python"]
```

### 5. Transformation Pattern
```python
# Square all numbers
numbers = [1, 2, 3, 4, 5]
squares = []
for num in numbers:
    squares.append(num ** 2)
print(squares)  # [1, 4, 9, 16, 25]

# Uppercase all strings
words = ["hello", "world"]
upper_words = []
for word in words:
    upper_words.append(word.upper())
print(upper_words)  # ["HELLO", "WORLD"]
```

### 6. Searching Algorithms

**Linear Search**
```python
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

numbers = [5, 2, 8, 1, 9]
print(linear_search(numbers, 8))  # 2
```

**Binary Search (sorted array)**
```python
def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1

numbers = [1, 3, 5, 7, 9, 11, 13]
print(binary_search(numbers, 7))  # 3
```

### 7. Sorting Algorithms

**Bubble Sort**
```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

numbers = [64, 34, 25, 12, 22, 11, 90]
bubble_sort(numbers)
print(numbers)  # [11, 12, 22, 25, 34, 64, 90]
```

**Selection Sort**
```python
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

numbers = [64, 25, 12, 22, 11]
selection_sort(numbers)
print(numbers)  # [11, 12, 22, 25, 64]
```

**Insertion Sort**
```python
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

numbers = [12, 11, 13, 5, 6]
insertion_sort(numbers)
print(numbers)  # [5, 6, 11, 12, 13]
```

---

# 11. Common Patterns and Techniques

## Two Pointer Technique
```python
# Check if palindrome
def is_palindrome(s):
    left = 0
    right = len(s) - 1
    
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    
    return True

print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False
```

## Sliding Window
```python
# Maximum sum of k consecutive elements
def max_sum_subarray(arr, k):
    max_sum = 0
    window_sum = sum(arr[:k])
    max_sum = window_sum
    
    for i in range(len(arr) - k):
        window_sum = window_sum - arr[i] + arr[i + k]
        max_sum = max(max_sum, window_sum)
    
    return max_sum

numbers = [1, 4, 2, 10, 23, 3, 1, 0, 20]
print(max_sum_subarray(numbers, 4))  # 39
```

## Frequency Counter
```python
# Count character frequencies
def char_frequency(text):
    freq = {}
    for char in text:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1
    return freq

text = "hello"
print(char_frequency(text))
# {'h': 1, 'e': 1, 'l': 2, 'o': 1}
```

## Prefix Sum
```python
# Build prefix sum array
def build_prefix_sum(arr):
    prefix = [0] * len(arr)
    prefix[0] = arr[0]
    
    for i in range(1, len(arr)):
        prefix[i] = prefix[i - 1] + arr[i]
    
    return prefix

numbers = [1, 2, 3, 4, 5]
prefix = build_prefix_sum(numbers)
print(prefix)  # [1, 3, 6, 10, 15]

# Range sum query: sum from index i to j
# sum(i, j) = prefix[j] - prefix[i-1]
```

## Greedy Approach
```python
# Coin change (greedy - works for certain coin systems)
def min_coins(amount, coins):
    coins.sort(reverse=True)
    count = 0
    
    for coin in coins:
        while amount >= coin:
            amount -= coin
            count += 1
    
    return count if amount == 0 else -1

coins = [25, 10, 5, 1]
print(min_coins(67, coins))  # 6 coins
```

## Dynamic Programming (Basic)
```python
# Fibonacci with memoization
def fibonacci(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    
    memo[n] = fibonacci(n-1, memo) + fibonacci(n-2, memo)
    return memo[n]

# Climbing stairs
def climb_stairs(n):
    if n <= 2:
        return n
    
    dp = [0] * (n + 1)
    dp[1] = 1
    dp[2] = 2
    
    for i in range(3, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    
    return dp[n]

print(climb_stairs(5))  # 8 ways
```

---

# 12. Debugging and Problem-Solving

## Common Errors

### 1. Syntax Errors
Errors in code structure
```python
# Missing colon
if x > 5
    print(x)  # SyntaxError

# Incorrect indentation
def greet():
print("Hello")  # IndentationError

# Unclosed parentheses
print("Hello"  # SyntaxError
```

### 2. Logic Errors
Code runs but gives wrong results
```python
# Wrong condition
for i in range(10):
    if i > 5:  # Should be i >= 5
        print(i)

# Off-by-one error
arr = [1, 2, 3, 4, 5]
for i in range(len(arr) + 1):  # IndexError!
    print(arr[i])
```

### 3. Runtime Errors
Errors during execution
```python
# Division by zero
result = 10 / 0  # ZeroDivisionError

# Index out of range
arr = [1, 2, 3]
print(arr[5])  # IndexError

# Type mismatch
num = "5"
print(num + 10)  # TypeError

# Accessing non-existent key
dictionary = {"a": 1}
print(dictionary["b"])  # KeyError
```

## Debugging Techniques

### 1. Print Debugging
```python
def find_max(numbers):
    print(f"Input: {numbers}")  # Debug print
    
    max_val = numbers[0]
    for i, num in enumerate(numbers):
        print(f"Step {i}: num={num}, max_val={max_val}")
        if num > max_val:
            max_val = num
    
    print(f"Result: {max_val}")
    return max_val
```

### 2. Trace Through Code
Manually follow execution step by step
```python
# Example: Finding sum
arr = [1, 2, 3]
total = 0

# Step 1: total = 0, i = 0, arr[0] = 1
# Step 2: total = 1, i = 1, arr[1] = 2
# Step 3: total = 3, i = 2, arr[2] = 3
# Step 4: total = 6

for num in arr:
    total += num
```

### 3. Test with Simple Cases
```python
# Test edge cases
def reverse_string(s):
    return s[::-1]

# Test cases
print(reverse_string(""))         # Empty string
print(reverse_string("a"))        # Single character
print(reverse_string("ab"))       # Two characters
print(reverse_string("hello"))    # Normal case
```

### 4. Use Assertions
```python
def divide(a, b):
    assert b != 0, "Division by zero!"
    return a / b

# This will raise AssertionError if b is 0
result = divide(10, 2)   # OK
# result = divide(10, 0) # AssertionError
```

## Problem-Solving Strategies

### 1. Break Down the Problem
```
Problem: Find all prime numbers up to N

Break down:
1. Loop through numbers from 2 to N
2. For each number, check if it's prime
3. To check prime: test divisibility from 2 to sqrt(number)
4. If no divisors found, it's prime
5. Store/print prime numbers
```

### 2. Use Examples
```
Problem: Count vowels in a string

Example: "hello"
- h: not vowel
- e: vowel (count = 1)
- l: not vowel
- l: not vowel
- o: vowel (count = 2)

Result: 2 vowels
```

### 3. Look for Patterns
```
Problem: Sum of 1 + 2 + 3 + ... + n

Pattern recognition:
1 = 1
1 + 2 = 3
1 + 2 + 3 = 6
1 + 2 + 3 + 4 = 10

Formula: sum = n * (n + 1) / 2
```

### 4. Start Simple, Then Optimize
```python
# First version: Works but slow
def find_duplicates(arr):
    duplicates = []
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] == arr[j] and arr[i] not in duplicates:
                duplicates.append(arr[i])
    return duplicates

# Optimized version: Use set
def find_duplicates_optimized(arr):
    seen = set()
    duplicates = set()
    for num in arr:
        if num in seen:
            duplicates.add(num)
        seen.add(num)
    return list(duplicates)
```

---

# 13. Practice Problems with Solutions

## Problem 1: Find Second Largest
```python
def find_second_largest(arr):
    if len(arr) < 2:
        return None
    
    first = second = float('-inf')
    
    for num in arr:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num
    
    return second if second != float('-inf') else None

# Test
numbers = [10, 5, 20, 8, 15]
print(find_second_largest(numbers))  # 15
```

## Problem 2: Reverse Words in String
```python
def reverse_words(sentence):
    words = sentence.split()
    reversed_words = words[::-1]
    return " ".join(reversed_words)

# Test
text = "Hello World Python"
print(reverse_words(text))  # "Python World Hello"
```

## Problem 3: Remove Duplicates
```python
def remove_duplicates(arr):
    result = []
    seen = set()
    
    for num in arr:
        if num not in seen:
            result.append(num)
            seen.add(num)
    
    return result

# Test
numbers = [1, 2, 2, 3, 4, 4, 5]
print(remove_duplicates(numbers))  # [1, 2, 3, 4, 5]
```

## Problem 4: Check Anagram
```python
def is_anagram(str1, str2):
    # Remove spaces and convert to lowercase
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    
    # Check length
    if len(str1) != len(str2):
        return False
    
    # Count characters
    char_count = {}
    
    for char in str1:
        char_count[char] = char_count.get(char, 0) + 1
    
    for char in str2:
        if char not in char_count:
            return False
        char_count[char] -= 1
        if char_count[char] < 0:
            return False
    
    return True

# Test
print(is_anagram("listen", "silent"))  # True
print(is_anagram("hello", "world"))    # False
```

## Problem 5: Rotate Array
```python
def rotate_array(arr, k):
    n = len(arr)
    k = k % n  # Handle k > n
    
    # Rotate by reversing parts
    arr[:] = arr[-k:] + arr[:-k]
    return arr

# Alternative method
def rotate_array_v2(arr, k):
    n = len(arr)
    k = k % n
    result = [0] * n
    
    for i in range(n):
        result[(i + k) % n] = arr[i]
    
    return result

# Test
numbers = [1, 2, 3, 4, 5]
print(rotate_array(numbers, 2))  # [4, 5, 1, 2, 3]
```

## Problem 6: Find Missing Number
```python
def find_missing(arr, n):
    # Array should contain numbers from 1 to n
    # One number is missing
    
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    
    return expected_sum - actual_sum

# Test
numbers = [1, 2, 4, 5, 6]
print(find_missing(numbers, 6))  # 3
```

## Problem 7: Merge Sorted Arrays
```python
def merge_sorted(arr1, arr2):
    result = []
    i = j = 0
    
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1
    
    # Add remaining elements
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    
    return result

# Test
arr1 = [1, 3, 5, 7]
arr2 = [2, 4, 6, 8]
print(merge_sorted(arr1, arr2))
# [1, 2, 3, 4, 5, 6, 7, 8]
```

## Problem 8: Pascal's Triangle
```python
def generate_pascals_triangle(n):
    triangle = []
    
    for i in range(n):
        row = [1]
        
        if i > 0:
            for j in range(1, i):
                row.append(triangle[i-1][j-1] + triangle[i-1][j])
            row.append(1)
        
        triangle.append(row)
    
    return triangle

# Print triangle
def print_pascals_triangle(n):
    triangle = generate_pascals_triangle(n)
    
    for row in triangle:
        print(" ".join(map(str, row)))

# Test
print_pascals_triangle(5)
```

## Problem 9: Longest Common Prefix
```python
def longest_common_prefix(strs):
    if not strs:
        return ""
    
    prefix = strs[0]
    
    for string in strs[1:]:
        while not string.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    
    return prefix

# Test
words = ["flower", "flow", "flight"]
print(longest_common_prefix(words))  # "fl"
```

## Problem 10: Valid Parentheses
```python
def is_valid_parentheses(s):
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping:
            top = stack.pop() if stack else '#'
            if mapping[char] != top:
                return False
        else:
            stack.append(char)
    
    return len(stack) == 0

# Test
print(is_valid_parentheses("()"))        # True
print(is_valid_parentheses("()[]{}"))    # True
print(is_valid_parentheses("(]"))        # False
print(is_valid_parentheses("([)]"))      # False
print(is_valid_parentheses("{[]}"))      # True
```

---

# 14. Best Practices

## Code Style

### 1. Naming Conventions
```python
# Variables and functions: lowercase with underscores
student_name = "Alice"
total_count = 100

def calculate_average(numbers):
    pass

# Constants: uppercase with underscores
MAX_SIZE = 100
PI = 3.14159

# Classes: PascalCase (for later courses)
class StudentRecord:
    pass
```

### 2. Comments
```python
# Single-line comment
x = 5  # Inline comment

"""
Multi-line comment
or docstring
"""

def calculate_area(radius):
    """
    Calculate the area of a circle.
    
    Args:
        radius: The radius of the circle
    
    Returns:
        The area of the circle
    """
    return 3.14159 * radius ** 2
```

### 3. Spacing and Indentation
```python
# Use 4 spaces for indentation
def my_function():
    if condition:
        do_something()

# Spaces around operators
x = 5 + 3
y = x * 2

# Blank lines for readability
def function1():
    pass


def function2():  # Two blank lines between functions
    pass
```

## Efficiency Tips

### 1. Avoid Unnecessary Loops
```python
# Bad: Nested loops for simple task
count = 0
for i in range(len(arr)):
    for j in range(len(arr)):
        if i == j:
            count += 1

# Good: Direct approach
count = len(arr)
```

### 2. Use Built-in Functions
```python
# Bad: Manual implementation
total = 0
for num in numbers:
    total += num

# Good: Use built-in
total = sum(numbers)

# Bad: Manual max finding
max_val = numbers[0]
for num in numbers:
    if num > max_val:
        max_val = num

# Good: Use built-in
max_val = max(numbers)
```

### 3. List Comprehensions (when appropriate)
```python
# Instead of:
squares = []
for x in range(10):
    squares.append(x ** 2)

# Use:
squares = [x ** 2 for x in range(10)]
```

## Error Prevention

### 1. Input Validation
```python
def divide(a, b):
    if b == 0:
        print("Error: Cannot divide by zero")
        return None
    return a / b

def get_positive_number():
    num = int(input("Enter positive number: "))
    while num <= 0:
        print("Must be positive!")
        num = int(input("Enter positive number: "))
    return num
```

### 2. Handle Edge Cases
```python
def find_average(numbers):
    # Handle empty list
    if len(numbers) == 0:
        return 0
    
    return sum(numbers) / len(numbers)

def get_first_element(arr):
    # Check if array is empty
    if not arr:
        return None
    return arr[0]
```

### 3. Use Try-Except (Basic)
```python
try:
    num = int(input("Enter a number: "))
    result = 100 / num
    print(result)
except ValueError:
    print("Invalid input! Please enter a number.")
except ZeroDivisionError:
    print("Cannot divide by zero!")
```

---

# 15. Time and Space Complexity (Introduction)

## Time Complexity

### O(1) - Constant Time
```python
# Accessing array element
arr = [1, 2, 3, 4, 5]
x = arr[2]  # Always takes same time

# Simple calculation
result = a + b
```

### O(n) - Linear Time
```python
# Single loop through array
def find_sum(arr):
    total = 0
    for num in arr:
        total += num
    return total
```

### O(n²) - Quadratic Time
```python
# Nested loops
def print_pairs(arr):
    for i in range(len(arr)):
        for j in range(len(arr)):
            print(arr[i], arr[j])
```

### O(log n) - Logarithmic Time
```python
# Binary search
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1
```

### O(n log n) - Linearithmic Time
```python
# Efficient sorting algorithms
arr.sort()  # Uses Timsort (O(n log n))
```

## Space Complexity

### O(1) - Constant Space
```python
# Using only a few variables
def find_max(arr):
    max_val = arr[0]
    for num in arr:
        if num > max_val:
            max_val = num
    return max_val
```

### O(n) - Linear Space
```python
# Creating new array of same size
def double_array(arr):
    result = []
    for num in arr:
        result.append(num * 2)
    return result
```

---

# 16. Final Tips and Resources

## Study Tips

1. **Practice Regularly**
   - Code every day, even if just for 30 minutes
   - Start with simple problems, gradually increase difficulty

2. **Understand, Don't Memorize**
   - Focus on understanding concepts
   - Be able to explain code in your own words

3. **Debug Your Own Code**
   - Don't immediately look at solutions
   - Use print statements to trace execution

4. **Read Others' Code**
   - Learn different approaches
   - See how experienced programmers solve problems

5. **Build Projects**
   - Apply concepts to real projects
   - Calculator, to-do list, simple games

## Common Mistakes to Avoid

1. **Not reading the problem carefully**
2. **Forgetting to handle edge cases**
3. **Using wrong variable names**
4. **Off-by-one errors in loops**
5. **Not testing code thoroughly**
6. **Mixing up = and ==**
7. **Forgetting to initialize variables**
8. **Infinite loops**

## Practice Problem Categories

1. **Basic I/O and Variables**
2. **Conditionals and Decision Making**
3. **Loops and Iteration**
4. **String Manipulation**
5. **List Operations**
6. **Searching and Sorting**
7. **Pattern Problems**
8. **Mathematical Problems**
9. **Logic and Brain Teasers**
10. **Algorithm Implementation**

## Next Steps

After mastering Programming 1 concepts:
- **Data Structures**: Linked lists, stacks, queues, trees
- **Advanced Algorithms**: Recursion, dynamic programming, graph algorithms
- **Object-Oriented Programming**: Classes, inheritance, polymorphism
- **File I/O**: Reading and writing files
- **Error Handling**: Advanced exception handling
- **Modules and Packages**: Code organization

---

# Conclusion

Programming is a skill that improves with practice. Don't get discouraged by errors or bugs—they're part of the learning process. Every programmer, no matter how experienced, started exactly where you are now.

**Key Takeaways:**
- Master the fundamentals before moving to advanced topics
- Practice consistently
- Break problems into smaller parts
- Test your code thoroughly
- Learn from mistakes
- Never stop learning

**Remember:** The best way to learn programming is by doing. Write code, make mistakes, debug, and write more code. Good luck on your programming journey!

---

## Quick Reference Cheat Sheet

### Input/Output
```python
name = input("Enter name: ")
age = int(input("Enter age: "))
print(f"Hello, {name}!")
```

### Loops
```python
for i in range(10):        # 0 to 9
    print(i)

while condition:
    # code
    break     # exit loop
    continue  # skip to next iteration
```

### Lists
```python
arr = [1, 2, 3]
arr.append(4)
arr.pop()
arr.sort()
len(arr)
max(arr), min(arr), sum(arr)
```

### Strings
```python
s = "Hello"
s.upper(), s.lower()
s.split()
s.replace("old", "new")
s[0:3]  # slicing
```

### Functions
```python
def function_name(parameters):
    # code
    return result
```

### Conditionals
```python
if condition:
    # code
elif another_condition:
    # code
else:
    # code
```
