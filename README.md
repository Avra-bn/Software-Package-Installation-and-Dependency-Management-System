# Project 8: Software Package Installation and Dependency Management System

## 1. Introduction

The Software Package Installation and Dependency Management System is a Python-based project designed to manage software package installation and removal efficiently.

Software packages often depend on other packages to function correctly. This project identifies the required dependencies, determines the correct installation sequence, checks available storage, and manages package removal.

It uses Graph Data Structures, Depth First Search (DFS), and Topological Sorting to ensure safe and organized package management.

## 2. Objectives

- To store package names, versions, storage requirements, and dependencies.
- To identify all dependencies required for installing a package.
- To generate a valid installation order.
- To detect circular dependencies.
- To prevent installation when storage is insufficient.
- To avoid reinstalling packages that are already installed.
- To prevent the removal of packages required by other installed packages.
- To identify and remove automatically installed dependencies that are no longer required.

## 3. Features

1. Package database containing names, versions, sizes, and dependencies.
2. Automatic dependency identification.
3. Correct installation sequence using Topological Sorting.
4. Circular dependency detection using DFS.
5. Storage availability verification.
6. Prevention of duplicate installations.
7. Safe package removal system.
8. Automatic detection of unused dependencies.
9. Final installed package status display.
10. Cancellation of installation if storage is insufficient.

## 4. Technologies Used

- Programming Language: Python
- Code Editor: Visual Studio Code
- Data Structures: Graph, Dictionary, List, and Set
- Algorithms: Depth First Search (DFS) and Topological Sorting
- Python Modules: Built-in Python features (no external modules required)

## 5. Python Concepts Used

- Variables
- Data Types
- Dictionary
- Lists
- Sets
- Functions
- Classes and Objects
- Conditional Statements (If-Else)
- Loops
- Recursion
- Exception Handling
- Graph Data Structure
- Depth First Search
- Topological Sorting

## 6. Project Folder Structure

```text
Software-Package-Manager/
│
├── package_manager.py
│
└── README.md
```

**File Description:**

- `package_manager.py` – Contains the main Python program for package installation, dependency checking, and removal.
- `README.md` – Contains project introduction, objectives, features, instructions, testing, and conclusion.

## 7. How to Run the Project

1. Install Python on your computer.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Execute the following command:

```bash
python package_manager.py
```

5. Enter the package name you want to install (A, B, C, D, E, or F).
6. The program will identify dependencies and calculate the required storage.
7. Enter a package name to remove it, or enter `N` to skip removal.
8. View the final installed package list.

## 8. Sample Input and Output

**Sample Package Information:**

| Package | Dependencies | Size   |
| ------- | ------------ | ------ |
| A       | B, C         | 120 MB |
| B       | D            | 80 MB  |
| C       | D, E         | 60 MB  |
| D       | None         | 40 MB  |
| E       | None         | 30 MB  |
| F       | B, E         | 100 MB |

**Sample Input:**

```text
Enter package to install: A
Enter package to remove: D
```

**Sample Output:**

```text
SOFTWARE PACKAGE MANAGEMENT SYSTEM

Available packages: A, B, C, D, E, F

Required dependencies: ['D', 'B', 'E', 'C']

Installation sequence: ['D', 'B', 'E', 'C', 'A']

Total storage required: 330 MB

Installed: D
Installed: B
Installed: E
Installed: C
Installed: A

Installed packages: ['A', 'B', 'C', 'D', 'E']

Removal blocked!
D is required by: ['B', 'C']

Final installed packages: ['A', 'B', 'C', 'D', 'E']

Program completed successfully.
```

## 9. Testing

The project can be tested with different package installation and removal scenarios, including:

- Installing packages with multiple dependencies.
- Installing packages without dependencies.
- Installing an already installed package.
- Checking storage availability.
- Detecting circular dependencies.
- Attempting to remove a required package.
- Removing a package and identifying unused dependencies.
- Testing invalid package names.

The program displays appropriate messages for successful installations, blocked removals, and failed installation requests.

## 10. Conclusion

This project demonstrates the implementation of a Software Package Installation and Dependency Management System using Python.

It provides practical knowledge of Graph Data Structures, Depth First Search, Topological Sorting, dictionaries, sets, recursion, and object-oriented programming.

The system manages package dependencies, verifies storage availability, prevents unnecessary installations, and identifies unused dependencies.

Overall, this project demonstrates how Python programming and data structure algorithms can be applied to solve real-world software management problems efficiently.

## 11. Author

**Name:** Avra Banerjee

**Department:** Computer Science and Engineering

**College:** Dr. B.C. Roy Engineering College, Durgapur
