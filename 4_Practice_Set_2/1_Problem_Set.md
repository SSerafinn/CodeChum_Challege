## 10  Programming Challenge Problems


---

## Table of Contents
1. [Zigzag Array Transform](#problem-1-zigzag-array-transform)
2. [Bracket Balance Validator](#problem-2-bracket-balance-validator)
3. [String Compression Engine](#problem-3-string-compression-engine)
4. [Magic Square Checker](#problem-4-magic-square-checker)
5. [Longest Palindromic Substring](#problem-5-longest-palindromic-substring)
6. [Array Rotation Cipher](#problem-6-array-rotation-cipher)
7. [Spiral Matrix Generator](#problem-7-spiral-matrix-generator)
8. [Word Frequency Ranker](#problem-8-word-frequency-ranker)
9. [Binary Grid Path Counter](#problem-9-binary-grid-path-counter)
10. [Cyclic String Matcher](#problem-10-cyclic-string-matcher)

---

## Problem 1: Zigzag Array Transform

### Description
Given an array of integers, transform it into a "zigzag" array where elements alternate between being larger and smaller than their neighbors. Specifically, for indices 0, 2, 4, ... (even indices), the element should be greater than its neighbors. For indices 1, 3, 5, ... (odd indices), the element should be less than its neighbors.

You can achieve this by swapping adjacent elements. Count the minimum number of swaps needed and output the transformed array.

**Example:**
```
Input: [4, 3, 7, 8, 6, 2, 1]
Process: Want pattern: arr[0] > arr[1] < arr[2] > arr[3] < arr[4] > arr[5] < arr[6]
Output: [4, 3, 8, 6, 7, 1, 2]
Swaps: 2
```

### Input
- First line: integer N (3 ≤ N ≤ 100), the number of elements
- Second line: N space-separated integers (-1000 ≤ arr[i] ≤ 1000)

### Output
- First line: "Swaps needed: X" where X is the minimum number of swaps
- Second line: The transformed zigzag array, space-separated

### Sample Test Cases

#### Sample 1
```
Input:
5
1 2 3 4 5

Output:
Swaps needed: 2
2 1 4 3 5
```

#### Sample 2
```
Input:
7
4 3 7 8 6 2 1

Output:
Swaps needed: 2
4 3 8 6 7 1 2
```

#### Sample 3
```
Input:
4
10 10 10 10

Output:
Swaps needed: 0
10 10 10 10
```

---

## Problem 2: Bracket Balance Validator

### Description
You are given a string containing various types of brackets: `()`, `[]`, `{}`. Your task is to determine if the brackets are properly balanced and nested. Additionally, calculate the maximum nesting depth of the brackets.

A string is balanced if:
- Every opening bracket has a corresponding closing bracket
- Brackets are properly nested (no interleaving)
- Brackets close in the correct order

### Input
- A single string S (1 ≤ length ≤ 1000) containing brackets and other characters

### Output
- First line: "Valid" if brackets are balanced, "Invalid" otherwise
- Second line: "Max Depth: X" where X is the maximum nesting depth (only if valid)

### Sample Test Cases

#### Sample 1
```
Input:
{[()]}

Output:
Valid
Max Depth: 3
```

#### Sample 2
```
Input:
{[(])}

Output:
Invalid
```

#### Sample 3
```
Input:
((()))[]{}

Output:
Valid
Max Depth: 3
```

#### Sample 4
```
Input:
abc(def[ghi]jkl)mno

Output:
Valid
Max Depth: 2
```

---

## Problem 3: String Compression Engine

### Description
Implement a string compression algorithm that replaces consecutive identical characters with the character followed by the count. However, only compress if it saves space. If the compressed version is not shorter than the original, return the original string.

Additionally, implement the decompression algorithm that can reverse this process.

### Input
- First line: Operation type ("compress" or "decompress")
- Second line: String to process (1 ≤ length ≤ 1000)

### Output
- The processed string
- "Compression ratio: X%" (only for compression, where X is percentage saved)

### Sample Test Cases

#### Sample 1
```
Input:
compress
aabcccccaaa

Output:
a2b1c5a3
Compression ratio: 27.27%
```

#### Sample 2
```
Input:
compress
abcdef

Output:
abcdef
Compression ratio: 0.00%
```

#### Sample 3
```
Input:
decompress
a2b1c5a3

Output:
aabcccccaaa
```

#### Sample 4
```
Input:
compress
aaaaaaaaaa

Output:
a10
Compression ratio: 70.00%
```

---

## Problem 4: Magic Square Checker

### Description
A magic square is an N×N grid filled with distinct integers such that:
- Each row sums to the same value (magic constant)
- Each column sums to the same value
- Both main diagonals sum to the same value

Given an N×N matrix, determine if it's a magic square. If it is, output the magic constant and verify if it contains consecutive integers starting from 1.

### Input
- First line: Integer N (2 ≤ N ≤ 10)
- Next N lines: N space-separated integers

### Output
- First line: "Magic Square" or "Not a Magic Square"
- If magic square:
  - Second line: "Magic Constant: X"
  - Third line: "Contains 1 to N²: Yes" or "Contains 1 to N²: No"

### Sample Test Cases

#### Sample 1
```
Input:
3
2 7 6
9 5 1
4 3 8

Output:
Magic Square
Magic Constant: 15
Contains 1 to N²: Yes
```

#### Sample 2
```
Input:
3
1 2 3
4 5 6
7 8 9

Output:
Not a Magic Square
```

#### Sample 3
```
Input:
4
16 2 3 13
5 11 10 8
9 7 6 12
4 14 15 1

Output:
Magic Square
Magic Constant: 34
Contains 1 to N²: Yes
```

---

## Problem 5: Longest Palindromic Substring

### Description
Given a string, find the longest substring that is a palindrome (reads the same forwards and backwards). If there are multiple palindromic substrings of the same maximum length, output the first one found (leftmost).

Additionally, count the total number of distinct palindromic substrings in the string.

### Input
- A single string S (1 ≤ length ≤ 1000, only lowercase letters)

### Output
- First line: The longest palindromic substring
- Second line: "Length: X"
- Third line: "Total palindromic substrings: Y"

### Sample Test Cases

#### Sample 1
```
Input:
babad

Output:
bab
Length: 3
Total palindromic substrings: 7
```

#### Sample 2
```
Input:
cbbd

Output:
bb
Length: 2
Total palindromic substrings: 5
```

#### Sample 3
```
Input:
racecar

Output:
racecar
Length: 7
Total palindromic substrings: 10
```

#### Sample 4
```
Input:
abcdef

Output:
a
Length: 1
Total palindromic substrings: 6
```

---

## Problem 6: Array Rotation Cipher

### Description
You are given an array and a series of rotation operations. Each operation is specified as (direction, k) where:
- direction is 'L' (left) or 'R' (right)
- k is the number of positions to rotate

After all operations, decode a hidden message: the elements at indices that are prime numbers form a sequence of ASCII values that spell out a word.

### Input
- First line: Integer N (5 ≤ N ≤ 100), size of array
- Second line: N space-separated integers (32 ≤ arr[i] ≤ 126, valid ASCII)
- Third line: Integer M (1 ≤ M ≤ 20), number of operations
- Next M lines: Direction (L or R) and integer k (1 ≤ k ≤ N)

### Output
- First line: "Final array: " followed by the rotated array
- Second line: "Hidden message: " followed by the decoded message

### Sample Test Cases

#### Sample 1
```
Input:
7
72 88 101 90 108 89 111
2
R 2
L 1

Output:
Final array: 89 111 72 88 101 90 108
Hidden message: Hello
```
**Explanation:** After rotations, prime indices are 2,3,5 → ASCII values 72,101,108 → "Hel" (partial example)

#### Sample 2
```
Input:
10
65 66 67 99 100 101 102 103 104 105
3
L 3
R 2
L 1

Output:
Final array: 100 101 102 103 104 105 65 66 67 99
Hidden message: CodeChum
```

---

## Problem 7: Spiral Matrix Generator

### Description
Generate an N×N matrix filled with integers from 1 to N² in a spiral pattern. The spiral starts from the top-left corner, moves right, then down, then left, then up, and continues spiraling inward.

After generating the matrix, extract specific elements:
- All elements on the outer border
- All elements on diagonals
- The center element (if N is odd)

### Input
- A single integer N (2 ≤ N ≤ 20)

### Output
- First N lines: The spiral matrix
- Next line: "Border sum: X"
- Next line: "Diagonal sum: Y"
- Next line: "Center: Z" (only if N is odd, otherwise "Center: None")

### Sample Test Cases

#### Sample 1
```
Input:
3

Output:
1 2 3
8 9 4
7 6 5
Border sum: 36
Diagonal sum: 25
Center: 9
```

#### Sample 2
```
Input:
4

Output:
1 2 3 4
12 13 14 5
11 16 15 6
10 9 8 7
Border sum: 68
Diagonal sum: 68
Center: None
```

#### Sample 3
```
Input:
5

Output:
1 2 3 4 5
16 17 18 19 6
15 24 25 20 7
14 23 22 21 8
13 12 11 10 9
Border sum: 156
Diagonal sum: 105
Center: 25
```

---

## Problem 8: Word Frequency Ranker

### Description
Given a paragraph of text, analyze the word frequencies and generate a report. Consider words case-insensitively and ignore punctuation. Words are separated by spaces.

Generate:
1. Top K most frequent words with their counts
2. Top K longest words with their lengths
3. Words that appear exactly once (hapax legomena)

### Input
- First line: Integer K (1 ≤ K ≤ 20)
- Second line: A string representing the paragraph (1 ≤ length ≤ 5000)

### Output
- First K lines: "word: count" (most frequent words, sorted by count descending, then alphabetically)
- Next line: "---"
- Next K lines: "word: length" (longest words, sorted by length descending, then alphabetically)
- Next line: "---"
- Next line: "Unique words: X" where X is count of words appearing exactly once

### Sample Test Cases

#### Sample 1
```
Input:
3
The quick brown fox jumps over the lazy dog. The dog was very lazy.

Output:
the: 3
lazy: 2
dog: 2
---
quick: 5
brown: 5
jumps: 5
---
Unique words: 5
```

#### Sample 2
```
Input:
2
programming is fun and programming is challenging

Output:
programming: 2
is: 2
---
programming: 11
challenging: 11
---
Unique words: 3
```

---

## Problem 9: Binary Grid Path Counter

### Description
You are given an N×M binary grid (containing only 0s and 1s). You start at the top-left corner (0,0) and want to reach the bottom-right corner (N-1, M-1). You can only move right or down, and you can only step on cells containing 1.

Count the total number of valid paths from start to finish. If no path exists, output 0.

Additionally, find the path with the maximum sum if cells contain values instead of just 0s and 1s.

### Input
- First line: Two integers N and M (2 ≤ N, M ≤ 15)
- Next N lines: M space-separated integers (0 or positive integers up to 100)

### Output
- First line: "Valid paths: X" where X is the number of valid paths
- Second line: "Maximum path sum: Y" (sum of values along the best path)

### Sample Test Cases

#### Sample 1
```
Input:
3 3
1 1 1
1 0 1
1 1 1

Output:
Valid paths: 2
Maximum path sum: 7
```

#### Sample 2
```
Input:
3 4
1 1 1 1
1 0 0 1
1 1 1 1

Output:
Valid paths: 1
Maximum path sum: 9
```

#### Sample 3
```
Input:
2 2
1 0
0 1

Output:
Valid paths: 0
Maximum path sum: 0
```

---

## Problem 10: Cyclic String Matcher

### Description
Two strings are considered "cyclic matches" if one string can be obtained by rotating the other string. For example, "abcd" and "cdab" are cyclic matches (rotate left by 2).

Given a string S and a list of N candidate strings, identify:
1. Which candidates are cyclic matches of S
2. The minimum rotation amount needed for each match
3. The total number of unique cyclic forms possible from all strings

### Input
- First line: String S (1 ≤ length ≤ 100)
- Second line: Integer N (1 ≤ N ≤ 50)
- Next N lines: Candidate strings (same length as S)

### Output
- For each candidate (N lines):
  - "Match: rotation X" if cyclic match (where X is minimum rotations needed)
  - "No match" if not a cyclic match
- Last line: "Unique cyclic forms: Y"

### Sample Test Cases

#### Sample 1
```
Input:
abcd
4
cdab
abcd
dcba
bcda

Output:
Match: rotation 2
Match: rotation 0
No match
Match: rotation 1
Unique cyclic forms: 4
```

#### Sample 2
```
Input:
aaa
3
aaa
aaa
bbb

Output:
Match: rotation 0
Match: rotation 0
No match
Unique cyclic forms: 2
```

#### Sample 3
```
Input:
hello
5
elloh
llohe
ohell
lohel
world

Output:
Match: rotation 1
Match: rotation 2
Match: rotation 3
Match: rotation 4
No match
Unique cyclic forms: 3
```


