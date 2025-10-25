# Formal Languages and Compilers - Assignments

## Authors
- **Sara Ruiz**
- **David Hernandez**

## Class Number
- 5730

## System Information

### Operating System
- Windows 11 (version 22H2)

### Programming Language
- Python 3.11.5

### Tools Used
- Visual Studio Code 1.84.2
- Git 2.42.0

---

# Assignment 1: DFA Minimization

## Overview
Implementation of the Table-Filling Algorithm for minimizing Deterministic Finite Automata (DFA) based on Kozen's Lecture 14.

## Running Instructions

### Prerequisites
- Python 3.x must be installed on your system
- No external libraries are required (uses only Python standard library)

### Execution Steps

1. Open a terminal/command prompt in the project directory
2. Run the program using Python:
   ```bash
   python Tarea01.py
   ```

3. **Input Format:**
   - First line: Number of test cases `c`
   - For each test case:
     - Line 1: Number of states `n` (states are numbered 0 to n-1)
     - Line 2: Alphabet symbols separated by spaces
     - Line 3: Final/accepting states separated by spaces
     - Next n lines: Transition table where each line contains n integers representing transitions for each symbol in the alphabet

4. **Output Format:**
   - For each test case, the program outputs equivalent state pairs in the format: `(p,q)` separated by spaces
   - Pairs are printed in lexicographic order with `p < q`
   - If no equivalent pairs exist, an empty line is printed

### Example

**Input:**
```
1
4
a b
2 3
1 2
3 0
1 2
3 0
```

**Output:**
```
(0,1) (2,3)
```

## Algorithm Explanation

This implementation follows the **Table-Filling Algorithm** for DFA minimization as described in Kozen's Lecture 14. The algorithm identifies equivalent states that can be merged without changing the language accepted by the automaton.

### Algorithm Steps:

1. **Initialization:**
   - Create a table for all distinct pairs of states {p,q} where p > q
   - Each cell represents whether states p and q are distinguishable

2. **Base Case (Initial Marking):**
   - Mark pair {p,q} if exactly one of them is a final state and the other is not
   - This is because final and non-final states are always distinguishable

3. **Iterative Refinement:**
   - Repeat until no changes occur:
     - For each unmarked pair {p,q}:
       - For each symbol `a` in the alphabet:
         - Check if the pair {δ(p,a), δ(q,a)} is marked
         - If yes, mark {p,q} as distinguishable
   - The intuition: if states p and q transition to distinguishable states on the same input, then p and q themselves must be distinguishable

4. **Result Collection:**
   - After the algorithm terminates, states p and q are equivalent (p ≈ q) if and only if {p,q} remains unmarked
   - Collect all unmarked pairs as equivalent state pairs
   - Sort lexicographically for consistent output

### Time Complexity
- **O(n² × |Σ|)** where n is the number of states and |Σ| is the alphabet size
- In the worst case, the while loop may iterate O(n) times
- Each iteration checks O(n²) pairs with O(|Σ|) symbol checks

### Space Complexity
- **O(n²)** for the marking table
- **O(n × |Σ|)** for the transition table

--- 

# Assignment 2: Left Recursion Elimination

## Overview
Implementation of Algorithm 4.19 from the Dragon Book for systematic elimination of left recursion from context-free grammars.

## Running Instructions

### Prerequisites
- Python 3.x must be installed on your system
- No external libraries are required (uses only Python standard library)

### Execution Steps

1. Open a terminal/command prompt in the project directory
2. Run the program using Python:
   ```bash
   python Tarea02.py
   ```

3. **Input Format:**
   - First line: Number of test cases `n`
   - For each test case:
     - Line 1: Number of production rules `k`
     - Next k lines: Production rules in the format `A -> α1 α2 ... αm`
       - Non-terminal: Single uppercase letter (left side of `->`)
       - Productions: Space-separated strings (right side of `->`)
       - Epsilon is represented as `e`

4. **Output Format:**
   - For each test case, outputs the transformed grammar without left recursion
   - Format: `A -> α1 α2 ... αm` (one rule per line)
   - Productions for each non-terminal are space-separated on the same line
   - Blank line between test cases (except after the last one)

### Example

**Input:**
```
1
2
S -> Sa b
```

**Output:**
```
S -> bZ
Z -> aZ e
```

## Algorithm Explanation

This implementation follows **Algorithm 4.19** from Aho, Sethi, and Ullman's "Compilers: Principles, Techniques, and Tools" (Dragon Book) for systematic elimination of left recursion from context-free grammars.

### Problem Statement

Left recursion occurs when a non-terminal A has a production of the form:
- **Immediate left recursion:** `A -> Aα | β`
- **Indirect left recursion:** `A -> Bγ` and `B -> Aδ` (through intermediate steps)

Left recursion is problematic for top-down parsers (like recursive descent parsers) because it can cause infinite loops.

### Algorithm Steps

The algorithm proceeds in two phases:

#### Phase 1: Eliminate Indirect Left Recursion

1. **Order the non-terminals:** A₁, A₂, ..., Aₙ (preserving input order)
2. **For i = 1 to n:**
   - **For j = 1 to i-1:**
     - Replace each production `Aᵢ -> Aⱼγ` with `Aᵢ -> δγ` for each `Aⱼ -> δ`
     - This systematically eliminates productions where Aᵢ derives Aⱼ with j < i
   - This ensures that after processing Aᵢ, it only has productions starting with:
     - Aₖ where k ≥ i, or
     - Terminal symbols

#### Phase 2: Eliminate Immediate Left Recursion

For each non-terminal A with productions:
- `A -> Aα₁ | Aα₂ | ... | Aαₘ | β₁ | β₂ | ... | βₙ`

Where:
- αᵢ are productions with immediate left recursion
- βᵢ are productions without left recursion

Transform into:
```
A -> β₁Z | β₂Z | ... | βₙZ
Z -> α₁Z | α₂Z | ... | αₘZ | e
```

Where Z is a fresh non-terminal (chosen from Z, Y, X, W, ... backwards through the alphabet).

### Detailed Implementation

1. **`eliminate_left_recursion(grammar)`:**
   - Main function implementing Algorithm 4.19
   - Processes non-terminals in order
   - Calls substitution and immediate elimination for each

2. **`eliminate_immediate_left_recursion(nonterminal, productions, used_nonterminals)`:**
   - Separates productions into α (recursive) and β (non-recursive)
   - Creates new non-terminal Z
   - Generates transformed productions

3. **`get_new_nonterminal(used_nonterminals)`:**
   - Generates fresh non-terminal symbols
   - Uses Z, Y, X, W, ... in reverse alphabetical order

### Example Walkthrough

**Input Grammar:**
```
S -> Sa | b
```

**Step 1:** Identify immediate left recursion
- α = ["a"] (recursive part)
- β = ["b"] (non-recursive part)

**Step 2:** Create new non-terminal Z

**Step 3:** Transform:
```
S -> bZ
Z -> aZ | e
```

### Time Complexity
- **O(n² × m × l)** where:
  - n = number of non-terminals
  - m = average number of productions per non-terminal
  - l = average length of production strings

### Space Complexity
- **O(n × m × l)** for storing the grammar and intermediate results

# References

## Assignment 1 - DFA Minimization
1. **Primary Source:** Kozen, Dexter C. "Automata and Computability" - Lecture 14: DFA Minimization
2. Hopcroft, John E., Motwani, Rajeev, and Ullman, Jeffrey D. "Introduction to Automata Theory, Languages, and Computation" (3rd Edition)
3. Algorithm reference: Table-Filling Algorithm (Myhill-Nerode Theorem application)

## Assignment 2 - Left Recursion Elimination
1. **Primary Source:** Aho, Alfred V., Sethi, Ravi, and Ullman, Jeffrey D. "Compilers: Principles, Techniques, and Tools" (Dragon Book) - Algorithm 4.19
2. Hopcroft, John E., Motwani, Rajeev, and Ullman, Jeffrey D. "Introduction to Automata Theory, Languages, and Computation"
3. Additional reference: Lecture notes on Context-Free Grammars and Parsing
4. Kozen, Dexter C. Automata and Computability. New York, NY: Springer New York, 1997.
5. perplexity (para entender la recursion)

---

# Project Structure

```
.
├── README.md           # This file
├── Tarea01.py          # Assignment 1: DFA Minimization
└── Tarea02.py         # Assignment 2: Left Recursion Elimination
```

