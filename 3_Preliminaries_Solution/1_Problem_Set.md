# National Programming Challenge 🏆🔥
## Preliminary Programming Problems for Group Stage 4

---

## Table of Contents
1. [Isogram Checker](#problem-1-isogram-checker)
2. [Alternating Char Pairs](#problem-2-alternating-char-pairs)
3. [Subsequence Extrema](#problem-3-subsequence-extrema)
4. [Signal Pattern Analyzer](#problem-4-signal-pattern-analyzer)
5. [Grid Path Sum Max](#problem-5-grid-path-sum-max)
6. [Minimal Transformation Cost](#problem-6-minimal-transformation-cost)
7. [Pascal's Symmetric Triangle](#problem-7-pascals-symmetric-triangle)
8. [Cascading Matrix Collapse](#problem-8-cascading-matrix-collapse)

---

## Problem 1: Isogram Checker

### Description
An isogram is a word that has no repeating letters, consecutive or non-consecutive. Write a program that checks if a given string is an isogram. The check must be case-insensitive, meaning characters 'A' and 'a' should be treated as the same letter.

For example, "background" is an isogram, but "hello" is not because the letter 'l' is repeated.

### Input
- A single string `s`

### Constraints
- The length of `s` is between 1 and 100 characters
- The string will only contain alphabetic characters (a-z, A-Z)

### Output
Print "Output: Isogram" if the string is an isogram, and "Output: Not an isogram" otherwise.

### Sample Test Cases

#### Sample 1
```
Input:
Enter a string: background

Output:
Output: Isogram
```

#### Sample 2
```
Input:
Enter a string: hello

Output:
Output: Not an isogram
```

#### Sample 3
```
Input:
Enter a string: Alphabet

Output:
Output: Not an isogram
```

---

## Problem 2: Alternating Char Pairs

### Description
You are given a string S consisting of lowercase English letters. Your task is to count the number of pairs of adjacent characters in the string where one character is a vowel and the other is a consonant. 

For example, in the string "apple":
- 'a' (vowel) is followed by 'p' (consonant), which is a valid pair
- 'p' (consonant) is followed by 'p' (consonant), which is not
- 'p' (consonant) is followed by 'l' (consonant), which is not
- 'l' (consonant) is followed by 'e' (vowel), which is a valid pair

A vowel is defined as one of 'a', 'e', 'i', 'o', 'u'. All other lowercase English letters are consonants.

### Input
The input will consist of a single line containing the string S.

### Constraints
- The length of S will be between 1 and 1000, inclusive
- Each character in S will be a lowercase English letter ('a'-'z')

### Output
Print a single integer representing the total count of alternating vowel-consonant or consonant-vowel pairs.

### Sample Test Cases

#### Sample 1
```
Input:
Enter the string: apple

Output:
Alternating pairs: 2
```

#### Sample 2
```
Input:
Enter the string: rhythm

Output:
Alternating pairs: 0
```

#### Sample 3
```
Input:
Enter the string: hello

Output:
Alternating pairs: 3
```

---

## Problem 3: Subsequence Extrema

### Description
A subsequence is a sequence that can be derived from another sequence by deleting some or no elements without changing the order of the remaining elements. Given a string S and an integer K, your task is to find two specific subsequences of length K: the one that comes first lexicographically (the smallest) and the one that comes last lexicographically (the largest).

Lexicographical comparison means comparing strings character by character, like in a dictionary. For example, "apple" is lexicographically smaller than "apricot" because at the third character, 'p' comes before 'r'.

### Input
- The first line of input will be a string S containing only lowercase English letters (1 ≤ length of S ≤ 100)
- The second line of input will be an integer K (1 ≤ K ≤ length of S)

### Output
Output two lines:
- The first line must contain the lexicographical# CodeChum NPC 2025 Practice Problems - Complete Set (20 Problems)

## Problem 1: Student Grade Calculator
**Topics:** Input operations, Arithmetic operators, Output operations, Selection structures (if-else)

**Problem Description:**
Write a program that calculates a student's final grade based on three exam scores. The program should compute the average and display whether the student passed or failed. A passing grade is 75 or above.

**Input:**
- Three integer scores (0-100)

**Output:**
- The average (with 2 decimal places)
- "Passed" if average >= 75, otherwise "Failed"

**Sample Input:**
```
85
90
78
```

**Sample Output:**
```
Average: 84.33
Result: Passed
```

---

## Problem 2: Pattern Printer with Loops
**Topics:** Iterative structures (nested loops), Output operations

**Problem Description:**
Write a program that prints a number pyramid pattern based on user input. The pattern should have n rows where n is provided by the user.

**Input:**
- An integer n (1 ≤ n ≤ 9)

**Output:**
- A number pyramid pattern

**Sample Input:**
```
5
```

**Sample Output:**
```
1
12
123
1234
12345
```

---

## Problem 3: String Reverser and Counter
**Topics:** Strings (string handling), Predefined string functions, Arrays

**Problem Description:**
Write a program that takes a string input, reverses it, and counts the number of vowels (a, e, i, o, u - case insensitive) in the original string.

**Input:**
- A string (max 100 characters)

**Output:**
- The reversed string
- The number of vowels

**Sample Input:**
```
CodeChum
```

**Sample Output:**
```
Reversed: muhCedoC
Vowels: 3
```

---

## Problem 4: Temperature Converter with Switch
**Topics:** Switch statement, Typecasting, Arithmetic operators, Predefined math functions

**Problem Description:**
Create a temperature converter that converts between Celsius, Fahrenheit, and Kelvin. The user chooses the conversion type using a menu.

**Input:**
- Choice (1-6)
- Temperature value (float)

**Menu:**
```
1. Celsius to Fahrenheit
2. Celsius to Kelvin
3. Fahrenheit to Celsius
4. Fahrenheit to Kelvin
5. Kelvin to Celsius
6. Kelvin to Fahrenheit
```

**Output:**
- Converted temperature (2 decimal places)

**Sample Input:**
```
1
25.0
```

**Sample Output:**
```
77.00
```

---

## Problem 5: Array Statistics Calculator
**Topics:** One-dimensional arrays, Array traversal, Arithmetic operators, Predefined math functions

**Problem Description:**
Write a program that reads n integers into an array and calculates the sum, average, maximum, and minimum values.

**Input:**
- An integer n (number of elements, 1 ≤ n ≤ 100)
- n integers

**Output:**
- Sum of all elements
- Average (2 decimal places)
- Maximum value
- Minimum value

**Sample Input:**
```
5
10 25 8 42 15
```

**Sample Output:**
```
Sum: 100
Average: 20.00
Maximum: 42
Minimum: 8
```

---

## Problem 6: Bitwise Operations Explorer
**Topics:** Bitwise operators, Output operations, Selection structures

**Problem Description:**
Write a program that performs various bitwise operations on two integers and displays the results.

**Input:**
- Two integers a and b

**Output:**
- a AND b
- a OR b
- a XOR b
- NOT a (bitwise complement)
- a left shift by 1
- b right shift by 1

**Sample Input:**
```
12
5
```

**Sample Output:**
```
AND: 4
OR: 13
XOR: 9
NOT a: -13
Left Shift a: 24
Right Shift b: 2
```

---

## Problem 7: Matrix Addition
**Topics:** Two-dimensional arrays, Nested loops, Array traversal, Arithmetic operators

**Problem Description:**
Write a program that reads two matrices (2D arrays) of the same dimensions and computes their sum.

**Input:**
- Two integers r and c (rows and columns, 1 ≤ r, c ≤ 10)
- r×c integers for first matrix
- r×c integers for second matrix

**Output:**
- The resulting matrix after addition

**Sample Input:**
```
2 3
1 2 3
4 5 6
7 8 9
10 11 12
```

**Sample Output:**
```
8 10 12
14 16 18
```

---

## Problem 8: Character Analysis Tool
**Topics:** Predefined character functions, While loop, Break/Continue, Boolean operators

**Problem Description:**
Write a program that analyzes a string character by character until it encounters a period (.) or reaches the end. Count uppercase letters, lowercase letters, digits, and spaces. Skip special characters (don't count them).

**Input:**
- A string (max 200 characters)

**Output:**
- Number of uppercase letters
- Number of lowercase letters
- Number of digits
- Number of spaces

**Sample Input:**
```
Hello World 2025!
```

**Sample Output:**
```
Uppercase: 2
Lowercase: 8
Digits: 4
Spaces: 2
```

---

## Problem 9: Simple Calculator with Nested Decisions
**Topics:** Nested decision structures, Arithmetic operators, Selection structures

**Problem Description:**
Create a calculator that performs basic operations (+, -, *, /, %). The program should validate that division/modulo by zero is not allowed.

**Input:**
- Two numbers (float)
- An operator character (+, -, *, /, %)

**Output:**
- Result of the operation (2 decimal places)
- Error message if division/modulo by zero

**Sample Input:**
```
10
5
+
```

**Sample Output:**
```
Result: 15.00
```

**Sample Input 2:**
```
10
0
/
```

**Sample Output 2:**
```
Error: Division by zero
```

---

## Problem 10: Prime Number Checker with For Loop
**Topics:** For loop, Boolean operators, Relational operators, Break statement

**Problem Description:**
Write a program that checks if a given number is prime. A prime number is greater than 1 and has no divisors other than 1 and itself.

**Input:**
- An integer n (1 ≤ n ≤ 10000)

**Output:**
- "Prime" if the number is prime
- "Not Prime" otherwise

**Sample Input:**
```
17
```

**Sample Output:**
```
Prime
```

**Sample Input 2:**
```
18
```

**Sample Output 2:**
```
Not Prime
```

---

## Problem 11: Escape Sequence Formatter
**Topics:** Escape sequences, Output operations, String handling

**Problem Description:**
Write a program that displays a formatted receipt with proper alignment using tabs and newlines. Read item names, quantities, and prices, then display a formatted receipt.

**Input:**
- Integer n (number of items, 1 ≤ n ≤ 5)
- For each item: name (string), quantity (int), price (float)

**Output:**
- Formatted receipt with tabs between columns

**Sample Input:**
```
3
Apple 5 20.50
Banana 10 15.00
Orange 3 25.75
```

**Sample Output:**
```
ITEM		QTY	PRICE	TOTAL
Apple		5	20.50	102.50
Banana		10	15.00	150.00
Orange		3	25.75	77.25
-----------------------------------
GRAND TOTAL:		329.75
```

---

## Problem 12: Assignment Operators Practice
**Topics:** Assignment operators (+=, -=, *=, /=, %=), Output operations

**Problem Description:**
Write a program that demonstrates all assignment operators. Start with an initial value and perform a series of operations using compound assignment operators.

**Input:**
- An integer n (initial value)
- Five integers representing values to: add, subtract, multiply, divide, and modulo

**Output:**
- Result after each operation

**Sample Input:**
```
100
50
20
2
5
3
```

**Sample Output:**
```
After +=: 150
After -=: 130
After *=: 260
After /=: 52
After %=: 1
```

---

## Problem 13: String Concatenation and Comparison
**Topics:** Predefined string functions, Relational operators, String handling

**Problem Description:**
Write a program that takes two strings and performs various string operations: concatenation, length comparison, and alphabetical comparison.

**Input:**
- Two strings (max 50 characters each)

**Output:**
- Concatenated string
- Which string is longer (or "Equal length")
- Which string comes first alphabetically

**Sample Input:**
```
Hello
World
```

**Sample Output:**
```
Concatenated: HelloWorld
Hello is shorter
Hello comes first alphabetically
```

---

## Problem 14: Fibonacci Sequence Generator
**Topics:** While loop, Arrays, Arithmetic operators

**Problem Description:**
Generate the first n numbers of the Fibonacci sequence and store them in an array. Display the sequence and the sum of all numbers.

**Input:**
- An integer n (1 ≤ n ≤ 20)

**Output:**
- The Fibonacci sequence
- Sum of all numbers in the sequence

**Sample Input:**
```
7
```

**Sample Output:**
```
Sequence: 0 1 1 2 3 5 8
Sum: 20
```

---

## Problem 15: Grade Distribution System
**Topics:** Arrays, For loop, If-else if-else statement, Relational operators

**Problem Description:**
Write a program that reads n student grades and categorizes them into grade brackets: A (90-100), B (80-89), C (70-79), D (60-69), F (below 60). Display how many students fall into each category.

**Input:**
- Integer n (number of students, 1 ≤ n ≤ 50)
- n integers (grades, 0-100)

**Output:**
- Count of students in each grade bracket

**Sample Input:**
```
8
95 87 76 92 65 58 81 73
```

**Sample Output:**
```
A: 2
B: 2
C: 2
D: 1
F: 1
```

---

## Problem 16: Matrix Transpose
**Topics:** Two-dimensional arrays, Nested loops, Array traversal

**Problem Description:**
Write a program that reads a matrix and displays its transpose (rows become columns and vice versa).

**Input:**
- Two integers r and c (rows and columns, 1 ≤ r, c ≤ 10)
- r×c integers

**Output:**
- The transposed matrix (c×r)

**Sample Input:**
```
3 2
1 2
3 4
5 6
```

**Sample Output:**
```
1 3 5
2 4 6
```

---

## Problem 17: Power Calculator with Math Functions
**Topics:** Predefined math functions, For loop, Typecasting

**Problem Description:**
Write a program that calculates the power of a number using both a loop and the built-in power function. Display both results and verify they match.

**Input:**
- Two integers: base and exponent (0 ≤ exponent ≤ 10)

**Output:**
- Result using loop
- Result using math function
- "Match" or "No Match"

**Sample Input:**
```
2
5
```

**Sample Output:**
```
Loop result: 32
Math function result: 32.00
Match
```

---

## Problem 18: Number Guessing with Break and Continue
**Topics:** While loop, Break, Continue, Relational operators, Boolean operators

**Problem Description:**
Create a number guessing game where the user has 5 attempts to guess a secret number between 1 and 50. Use continue for invalid inputs (outside range) and break when guessed correctly.

**Input:**
- Secret number (1-50)
- Up to 5 guesses

**Output:**
- Hints ("Too high" or "Too low") for each guess
- "Correct!" when guessed
- "Game over" if not guessed in 5 attempts

**Sample Input:**
```
25
30
20
25
```

**Sample Output:**
```
Too high
Too low
Correct! You guessed in 3 attempts.
```

---

## Problem 19: Palindrome Checker
**Topics:** String handling, Predefined string functions, For loop, Boolean operators

**Problem Description:**
Write a program that checks if a given string is a palindrome (reads the same forwards and backwards). Ignore spaces and case.

**Input:**
- A string (max 100 characters)

**Output:**
- "Palindrome" or "Not a palindrome"

**Sample Input:**
```
A man a plan a canal Panama
```

**Sample Output:**
```
Palindrome
```

**Sample Input 2:**
```
Hello
```

**Sample Output 2:**
```
Not a palindrome
```

---

## Problem 20: Student Record System
**Topics:** Two-dimensional arrays, Arrays, String handling, Nested loops, Selection structures

**Problem Description:**
Create a simple student record system that stores names and three test scores for n students. Calculate and display each student's average and overall class average.

**Input:**
- Integer n (number of students, 1 ≤ n ≤ 10)
- For each student: name (string) and three test scores (integers)

**Output:**
- Each student's name and average (2 decimal places)
- Class average (2 decimal places)

**Sample Input:**
```
3
Alice 85 90 88
Bob 78 82 80
Charlie 92 95 93
```

**Sample Output:**
```
Alice: 87.67
Bob: 80.00
Charlie: 93.33
Class Average: 87.00
```

---
ly smallest subsequence of length K
- The second line must contain the lexicographically largest subsequence of length K

### Sample Test Cases

#### Sample 1
```
Input:
Enter string: abacaba
Enter length K: 3

Output:
Smallest: aaa
Largest: cba
```

#### Sample 2
```
Input:
Enter string: zyxw
Enter length K: 2

Output:
Smallest: xw
Largest: zy
```

#### Sample 3
```
Input:
Enter string: topcoder
Enter length K: 4

Output:
Smallest: cder
Largest: tpor
```

---

## Problem 4: Signal Pattern Analyzer

### Description
You are developing a Signal Pattern Analyzer. The program must process a sequence of integer signals based on a secret key. The transformation rule depends on both the signal's value and its position (index) in the sequence.

### Transformation Logic

**For each signal at an even index (0, 2, 4, ...):**
- If the signal value is even, the transformed value is `signal + key`
- If the signal value is odd, the transformed value is `signal - key`

**For each signal at an odd index (1, 3, 5, ...):**
- If the signal value is divisible by 3, the transformed value is `signal XOR key` (bitwise XOR)
- Otherwise, the signal remains unchanged

After transforming all signals, you need to analyze the results. Your program must count how many of the transformed signals are strictly positive (> 0) and calculate their sum.

### Input
- The first line contains an integer N, the number of signals (1 ≤ N ≤ 100)
- The second line contains N space-separated integers, representing the signals (-1000 ≤ signal[i] ≤ 1000)
- The third line contains an integer key (1 ≤ key ≤ 100)

### Output
- The first line should print `Transformed Signals:` followed by the array of transformed signals, separated by spaces
- The second line should print `Valid Signals Count:` followed by the count of positive transformed signals
- The third line should print `Sum of Valid Signals:` followed by the sum of all positive transformed signals

### Sample Test Cases

#### Sample 1
```
Input:
Enter the number of signals: 5
Enter the signals: 10 21 30 7 50
Enter the key: 10

Output:
Transformed Signals: 20 31 40 7 60
Valid Signals Count: 5
Sum of Valid Signals: 158
```

#### Sample 2
```
Input:
Enter the number of signals: 4
Enter the signals: 5 10 -15 30
Enter the key: 20

Output:
Transformed Signals: -15 10 -35 10
Valid Signals Count: 2
Sum of Valid Signals: 20
```

#### Sample 3
```
Input:
Enter the number of signals: 6
Enter the signals: 1 9 2 12 3 15
Enter the key: 42

Output:
Transformed Signals: -41 35 44 38 -39 37
Valid Signals Count: 4
Sum of Valid Signals: 154
```

---

## Problem 5: Grid Path Sum Max

### Description
You are given a grid (2D array) of positive integers with R rows and C columns. You start at the top-left cell (0, 0) and want to reach the bottom-right cell (R-1, C-1). From any cell (r, c), you can only move to the cell immediately to its right (r, c+1) or to the cell immediately below it (r+1, c).

Your goal is to find a path from the top-left to the bottom-right corner such that the sum of all numbers along this path is maximized. Output this maximum possible sum.

### Example
Consider the following grid:
```
1 2 3
4 5 6
7 8 9
```

A possible path from (0,0) to (2,2) is:
- 1 → 4 → 7 → 8 → 9

with a total sum of:
- 1 + 4 + 7 + 8 + 9 = 29

This is the maximum possible sum for this grid.

### Input
- The first line contains two integers, R and C, representing the number of rows and columns, respectively
- The next R lines each contain C integers, representing the values in the grid

### Constraints
- 1 ≤ R, C ≤ 100
- 1 ≤ grid[i][j] ≤ 1000

### Output
The maximum sum of cell values along any valid path from (0,0) to (R-1, C-1).

### Sample Test Cases

#### Sample 1
```
Input:
Enter R and C: 3 3
Enter the grid:
1 2 3
4 5 6
7 8 9

Output:
Maximum path sum: 29
```

#### Sample 2
```
Input:
Enter R and C: 1 5
Enter the grid:
10 20 30 40 50

Output:
Maximum path sum: 150
```

#### Sample 3
```
Input:
Enter R and C: 5 1
Enter the grid:
10
20
30
40
50

Output:
Maximum path sum: 150
```

---

## Problem 6: Minimal Transformation Cost

### Description
You are given:
- Two strings, `startWord` and `endWord`, both of equal length
- A list of character transformations, each represented as a tuple (u, v, w), meaning:
  - You can transform character u into character v with a cost of w

These transformations can be chained. For example, if:
- 'A' → 'B' costs 2, and
- 'B' → 'C' costs 3,
- then you can transform 'A' → 'C' at a total cost of 5

### Objective
Transform `startWord` into `endWord`, character by character, such that:
- For each position i, you compute the minimum cost to transform `startWord[i]` into `endWord[i]` using the available transformations
- The total transformation cost is the sum of these individual character transformation costs

### Input
- The first line contains the string `startWord` (1 ≤ length ≤ 1000)
- The second line contains the string `endWord` (same length as `startWord`)
- The third line contains an integer n (1 ≤ n ≤ 500), the number of available transformations
- The next n lines each contain a character u, a character v, and an integer w (1 ≤ w ≤ 1000), representing a transformation from u to v with cost w

### Output
A single integer representing the minimum total cost to transform `startWord` to `endWord`. If the transformation is not possible, print -1.

### Sample Test Cases

#### Sample 1
```
Input:
Enter startWord: A
Enter endWord: B
Enter number of transformations: 1
Enter transformations:
A B 100

Output:
Minimal Transformation Cost: 100
```

#### Sample 2
```
Input:
Enter startWord: ACE
Enter endWord: BDF
Enter number of transformations: 3
Enter transformations:
A B 10
C D 20
E F 30

Output:
Minimal Transformation Cost: 60
```

#### Sample 3
```
Input:
Enter startWord: X
Enter endWord: Z
Enter number of transformations: 3
Enter transformations:
X Y 10
Y Z 10
X Z 25

Output:
Minimal Transformation Cost: 20
```

---

## Problem 7: Pascal's Symmetric Triangle

### Description
Pascal's Triangle is a triangular array of binomial coefficients. It begins with 1 at the top, and each number below is the sum of the two numbers directly above it. If there is only one number above, it's considered 0 on the other side. This results in 1s along the edges of the triangle.

Your task is to generate and print Pascal's Triangle up to N rows. The output should be neatly formatted, with each row centered, and numbers aligned such that the entire triangle forms a symmetric shape. The spacing between numbers and rows should adjust dynamically based on the largest number in the triangle to maintain perfect alignment.

### Example
For N=4:
```
   1
  1 1
 1 2 1
1 3 3 1
```

**Note:** For larger N, the numbers will grow, and the spacing needs to adapt to ensure symmetric output.

### Input
The input will consist of a single integer N (1 ≤ N ≤ 20), representing the number of rows to generate for Pascal's Triangle.

### Output
Print the Pascal's Triangle with N rows, following the symmetric and dynamic spacing requirements as described above. Each number should be followed by a single space, except for the last number in each row, which should be followed by a newline. Ensure that the entire triangle is centered horizontally.

### Sample Test Cases

#### Sample 1
```
Input:
Enter number of rows: 1

Output:
1
```

#### Sample 2
```
Input:
Enter number of rows: 2

Output:
1
1 1
```

#### Sample 3
```
Input:
Enter number of rows: 4

Output:
1
1 1
1 2 1
1 3 3 1
```

---

## Problem 8: Cascading Matrix Collapse

### Description
You are given an N × N matrix of non-negative integers and an integer K. Your task is to simulate a process of "cascading collapses" on this matrix.

### The Process

The process occurs in rounds. In each round, the following steps are performed:

**1. Identification:**
Identify all 2×2 blocks of cells within the matrix whose sum is perfectly divisible by K. A 2×2 block is defined by its top-left corner (r, c) and includes cells:
- (r, c)
- (r+1, c)
- (r, c+1)
- (r+1, c+1)

**2. Update Calculation:**
For each identified collapsible block, calculate its average value, which is the sum of its four cells divided by 4 (using integer division).

**3. Matrix Update:**
A new matrix is formed. For each cell (i, j):
- If the cell was not part of any collapsible block, its value remains unchanged
- If the cell was part of one or more collapsible blocks, its new value is the integer average of the averages of all the collapsible blocks it belonged to. For example, if a cell is in two collapsible blocks with averages A1 and A2, its new value is (A1 + A2) / 2

The process repeats until a full round is completed with no changes to any cell values in the matrix. You need to determine the total number of rounds (transformations) that were executed before the matrix stabilized and output the final state of the matrix.

### Input
- The first line of input contains two integers, N and K, separated by a space, where N is the size of the square matrix and K is the divisor
  - 2 ≤ N ≤ 100
  - 1 ≤ K ≤ 1000
- The next N lines each contain N space-separated integers, representing the initial state of the matrix
  - 0 ≤ matrix[i][j] ≤ 1,000,000

### Output
- First, print `Total rounds:` followed by the number of rounds executed
- Then, print `Final matrix:` followed by the N × N matrix in its final state. Each row of the matrix should be on a new line, with elements separated by spaces

### Sample Test Cases

#### Sample 1
```
Input:
Enter N and K: 3 10
Enter the matrix:
4 6 1
6 4 1
1 1 1

Output:
Total rounds: 1
Final matrix:
5 5 1
5 5 1
1 1 1
```

**Explanation:**
- The 2×2 block at (0,0) has sum 4+6+6+4=20, divisible by 10
- Average = 20/4 = 5
- All four cells in this block become 5

#### Sample 2
```
Input:
Enter N and K: 4 4
Enter the matrix:
2 2 2 2
6 6 6 6
1 1 1 1
1 1 1 1

Output:
Total rounds: 1
Final matrix:
4 4 4 4
4 4 4 4
1 1 1 1
1 1 1 1
```

**Explanation:**
- Multiple 2×2 blocks in the top rows are collapsible
- The overlapping cells get averaged values from all blocks they belong to

#### Sample 3
```
Input:
Enter N and K: 3 10
Enter the matrix:
1 1 1
1 19 1
1 9 1

Output:
Total rounds: 1
Final matrix:
1 1 1
7 7 7
7 7 7
```

**Explanation:**
- The 2×2 block at (1,0) has sum 1+19+1+9=30, divisible by 10
- Average = 30/4 = 7 (integer division)
- The 2×2 block at (1,1) has sum 19+1+9+1=30, also divisible by 10
- Cells update based on which blocks they belong to

---

## General Tips for All Problems

### Problem-Solving Approach
1. **Read the problem carefully** - Understand input/output format
2. **Work through examples by hand** - Trace the logic step by step
3. **Identify the algorithm** - What technique is needed?
4. **Plan your solution** - Write pseudocode first
5. **Implement carefully** - Handle edge cases
6. **Test thoroughly** - Use all sample test cases

### Common Techniques Used
- **String manipulation** (Problems 1, 2)
- **Greedy algorithms** (Problem 3)
- **Array transformations** (Problem 4)
- **Dynamic programming** (Problem 5)
- **Graph algorithms (shortest path)** (Problem 6)
- **Mathematical patterns** (Problem 7)
- **Simulation** (Problem 8)

### Debugging Checklist
- ✓ Check array bounds
- ✓ Handle edge cases (empty input, size 1, etc.)
- ✓ Verify loop conditions
- ✓ Test with sample inputs
- ✓ Check data types and conversions
- ✓ Look for off-by-one errors

---

## Good Luck! 🚀

Remember: Break down each problem into smaller steps, test your logic with the samples, and don't hesitate to trace through your code manually if something isn't working as expected.