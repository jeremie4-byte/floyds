# README #

### Project Overview ###

This project compares two implementations of the Floyd–Warshall shortest-path algorithm. The source code is divided into three subfolders within the `src` directory:

* **iterative** – Implements Floyd–Warshall using the traditional three-loop approach.
* **recursion** – Implements Floyd–Warshall using a recursive strategy.
* **tests** - Implements unit tests and performance tests of borht recursive_floyd.py and iteratrive_floyd.py

The iterative solution uses three variables to traverse the graph:

* `start_node` represents the source node (row index).
* `end_node` represents the destination node (column index).
* `intermediate` represents a potential intermediate node through which a shorter path may be found.

The recursive solution also uses three variables to traverse the graph by recursively calling itself:

* `middle_loop` represents the source node (row index).
* `inner_loop` represents the destination node (column index).
* `outer_loop` represents a potential intermediate node through which a shorter path may be found.

Complementing these implementations is a `tests` subfolder containing both unit and performance tests for the iterative and recursive versions of the Floyd–Warshall algorithm. The `iterative_floyd.py` and `recursive_floyd.py` modules were imported to verify the accuracy of the iterative loops, as well as the recursive base cases and recursive traversal logic.

Both implementations operate on an adjacency matrix and produce the shortest distance between every pair of nodes in the graph.


### What is this repository for? ###
* Version: 0.1

This repository exists for four reasons: 
* To demonstrate how the Floyd–Warshall algorithm can be implemented using both iterative and recursive approaches.
* To validate the correctness of both implementations through unit tests covering loop control logic, base cases, and   conditional branches.
* To compare the runtime performance of each approach to evaluate the overhead associated with recursion and iteration.
* To generate a technical report that analyses the trade-offs between iterative and recursive implementations in terms of readability, maintainability, algorithmic complexity, and execution efficiency.

### How do I get set up? ###

1. Install Python 3.x (recommended 3.10 or later) from https://www.python.org/downloads/
    * During installation, ensure "Add Python to PATH" is selected.
2. Verify the installation by opening a terminal and running:
    * python --version (Windows)
    * python3 --version (macOS/Linux)
3. Download the project files from the Kaplan VLE portal (Week 5 – Mid-Module Assignment – completed version).
4. Extract the downloaded ZIP file to a local folder.
5. Open the project folder in Visual Studio Code (or any Python-compatible IDE).

### Running the scripts ###

1. To run iterative_floyd.py follow these steps:
    * Open a terminal and navigate to the project directory: /path/to/floyds/src/iterative
    * Run the script: python iterative_floyd.py
    * If Python is not recognised on macOS use the following command: python3 iterative_floyd.py

2. To run recursive_floyd.py follow these steps: 
    * Open a terminal and navigate to the navigate to the project directory: /path/to/floyds/src/recursion
    * Run the script: python recursive_floyd.py
    * If Python is not recognised on macOS use the following command: python3 recursive_floyd.py

3. To run unittests.py follow these steps:
    * Open a terminal and navigate to the navigate to the project directory: /path/to/floyds/src/tests
    * Run the script: python unittests.py
    * If Python is not recognised on macOS use the following command: python3 unittests.py

4. To run performance_test .py follow these steps:
    * Open a terminal and navigate to the navigate to the project directory: /path/to/floyds/src/tests
    * Run the script: python performance_test.py
    * If Python is not recognised on macOS use the following command: python3 performance_test.py

### Requirements ### 

* Python 3.10 or later (tested on Python 3.13)
* No external dependencies are required; all modules used are part of the Python standard library (`sys`, `time`, `itertools`, `unittest`)

