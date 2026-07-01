# MSCS532 - Assignment 1: Insertion Sort in Descending Order

## Assignment Overview

This repository contains the solution for **Assignment 1** of MSCS532. The main objectives were:

- Set up a professional Python development environment on Ubuntu
- Install and configure Visual Studio Code (VS Code) with necessary extensions
- Create a GitHub repository with proper version control (minimum 3 commits)
- Implement the **Insertion Sort** algorithm from Chapter 2 of *Introduction to Algorithms* (Cormen et al.), modified to sort arrays in **monotonically decreasing order**

---

## Development Environment

- **Operating System**: Ubuntu
- **Python Version**: 3.12
- **IDE**: Visual Studio Code
  - Python extension by Microsoft
  - Code Runner extension
- **Version Control**: Git + GitHub

---

## Project Structure

```
MSCS532_Assignment1/
├── insertion_sort_descending.py
├── README.md
└── Report.docx
```


### Test Results

```
Insertion Sort - Monotonically Decreasing Order

Test 1:
Original: [31, 41, 59, 26, 41, 58]
Sorted (Descending): [59, 58, 41, 41, 31, 26]
--------------------------------------------------
Test 2:
Original: [5, 2, 4, 6, 1, 3]
Sorted (Descending): [6, 5, 4, 3, 2, 1]
--------------------------------------------------
Test 3:
Original: [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
Sorted (Descending): [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
--------------------------------------------------
Test 4:
Original: [1, 3, 2, 5, 4]
Sorted (Descending): [5, 4, 3, 2, 1]
--------------------------------------------------
Test 5:
Original: []
Sorted (Descending): []
--------------------------------------------------
```

The algorithm correctly handles random arrays, already sorted arrays, reverse-sorted arrays, and edge cases (including empty arrays).

---

## Version Control

This repository demonstrates proper use of version control with **at least 3 commits**:

1. Initial implementation of the Insertion Sort algorithm
2. Added documentation and function comments
3. Added comprehensive test cases and final refinements

---

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/VikramTekula/MSCS532_Assignment1.git
   ```

2. Navigate to the project folder:
   ```bash
   cd MSCS532_Assignment1
   ```

3. Run the script:
   ```bash
   python3 insertion_sort_descending.py
   ```

---

## References

- Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.).
- Assignment guidelines provided by the instructor.
