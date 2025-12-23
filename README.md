# Programming Assignment 1: Minesweeper Game

## Overview
In this assignment you will implement the classic **Minesweeper** game as a Python console application. 
The goal is to demonstrate your ability to work with **functions, lists, sets, dictionaries**, and robust **exception handling**.  

## Before You Begin
- Read this document carefully. 
- Double check the timeline for this PA.
- We expect a comprehensive use of exception handling and user input validation as well as the use of typehints and docstrings.


## About the Game
If you never played, [here is an online version](https://minesweeper.online/game/3815444623) you can use to play the "real thing".

The game starts with a board ($9\times 9$ for beginners but can be any size) in which each tile (cell) represents a space in the terrain.

![](./mines.png)

Your goal is to find a given number of mines ($10$ in this case) without stepping into one! 
You achieve this by clicking on one of these tiles. 
If the tile didn't have a mine, it will show you a number representing how many mines are around it.

![](./mines_started.jpg)

If you think there is a mine on a particular tile, you can mark it (flag it) as suspicious.

![](./mines_flagged.png)

Of course, if you step on a tile that has a mine, well... GAME OVER.

![](./mines_boom.png)

Your goal is to have stepped into (visited) all but the mines, and have the mines flagged. 


## Learning Objectives
- Demonstrate mastery of Python basics: functions, data structures, exception handling.  
- Apply **abstraction** by organizing logic into reusable functions.  
- Practice **black-box** and **clear-box testing**.  
- Gain experience with **robust error handling** and validation.  


## Learning Outcomes
- After completing this assignment, you should be able to:  
  1. Write and organize Python functions into modules.  
  2. Validate inputs and raise meaningful exceptions.  
  3. Apply top-down design and abstraction to write clean, readable, maintainable code,.  
  4. Implement and test a moderately complex program.  


## What to do?
You will write your code in `mines.py` (core functions), and create a console game in `game.py`.  

### Core Program

The main map (`board`) is implemented as a **zero-indexed 2D list**, but what you store for each cell is totally up to you. 
Keep in mind, we **will assess whether you used the data structures we discussed so far efficiently** during the code review.


The core program is implemented in `mines.py`, do **not** implement the main game program here.
All the following functions are expected. 
You may write helper functions, but do not change interface of the ones listed here.

- **Board initialization** can be done randomly or from a file. 
  - Board Restrictions
    - The minimum board size is $4\times 4$.
    - The board cannot have more than $26$ columns (width) and more than $50$ rows (height)
    - There must be at least 5 mines in the board.
  - **Coordinate System**
    - Rows are numbered number ($1\dots N$) 
    - Columns are letter-based ($A\dots Z$). 
    - E.g., `(1,A)` is the top-left and `(9,I)` is the bottom-right tile in a $9\times9$ board.
  - `initialize_board_random(board_height, board_width, mine_count, seed=None)`  
    - Creates a new $H\times W$ board with random mines. 
    - Validates dimensions and guarantees unique mine placement.  
  - `initialize_board_file(board_height, board_width, filename)`  
    - Creates a new $H\times W$ board with mines coordinates fed from a file. 
    - Validates dimensions and guarantees unique mine placement.  
    - File Format:
      - Text file —utf-8 encoded— with one mine coordinate per line
      - The coordinate format is `(x,y)` for `(row,column)`.
      - You need to check the integrity of the file (i.e., that the file makes sense for your board).
      - Spaces/tabs may be added and should not impact the outcome. 
    - Skips invalid lines.
      - If the line contains anything else but a coordinate in the format described, just ignore that line. Similarly if the coordinate is outside the board.
- `validate_board_dimensions(board)`  
  - Validate that the argument is a proper 2D board; raises `ValueError` if not. 
    - you can raise different messages in the error object.
  - Used in action functions, like `display_board`
  - Returns `True` if the board is valid.  
  - This function does not care about the content of the board, just the shape.

- `display_board(board)`  
  - Returns a string representing the board. 
  - Uses these symbols to represent the map:  
    - `o` → hidden (lowercase O), this has not been visited yet.  
    - `@` → marked/flagged, the user marked as a possible mine. 
    - ` ` → visited with 0 adjacent mines  
    - `1–8` → number of adjacent mines  
      - adjacent mines include up/down, left/right, and corner neighboring cells (up to 8 cells).
  - Example:
    ```
    |---| A | B | C | D |...
    |001| o | 1 | o |   |...
    |002| o | @ | o | o |...
    |003| o | o | 2 | o |...
    ...
    ```

- `visit(board, row, col)`  
  - Visits a cell. 
  - If there is no mine, then you need to take the actions to mark that cell as visited.
  - Raises:  
    - `RuntimeError` with message `BOOM! GAME OVER!` if there's a mine  
    - `ValueError` with message `Cell already visited` if the cell was already visited  

- `change_mark(board, row, col)`  
  - Toggle mark/flag on a cell. 
  - The user does **not** visit this cell by marking it.
  - Raises `ValueError` if the cell is already visited.  

- `validate_game(board)`  
  - Determine win/lose conditions. This will be the end of the game!  
    - Raises:
      - `RuntimeError` with message `User Defeated` if unvisited and unmarked cells remain.  
      - `RuntimeError` with message `USER LOST-Not a mine at x,y.` (with the correct x,y coordinates) if incorrect marks/flags exist.  
    - Return `"YOU WIN!!!"` otherwise.  

- `actions_from_file(board, filename)`  
  - Apply a sequence of actions read from a file (utf-8 encoded).
  - The file is expected to have `(Action\nCoord)*`, i.e., each action is represented in two lines. 
    - If the format is not correct, raise a `RuntimeError`.
    - For each two line pairs:
      - The first line will describe the action.
        - Either `M`: for mark/flag, or `V`: for visit. 
        - Raise a `RuntimeError` for any other value. 
      - The second line will have the coordinates to execute the action.
        - The coordinate handling is as described for initialization.
    - Example:
        ```
        V
        (1,D)
        V
        (2,C)
        V
        (2,D)
        ```


### Main Program
You must implement your main program (`game.py`) to run the game as you like. 
We will not test this automatically but during the code review. 

#### Example of Possible Game
- Initialize the board with user inputs.
- Give the user the options to:
    - Step into a tile (visit)
    - Flag/unflag (mark) a tile
    - Check for victory (beware that if it is not complete, the user will lose.)
    - Quit (abandon game)

```
Welcome to Minesweeper!
|---| A | B | C | D | E | F |
|001| o | o | o | o | o | o |
|002| o | o | o | o | o | o |
|003| o | o | o | o | o | o |
|004| o | o | o | o | o | o |
|005| o | o | o | o | o | o |
|006| o | o | o | o | o | o |

Enter action (V=visit, M=mark, D=Done, Q=quit): V
Enter coordinate (e.g., 3,B): 1,A
...
```

---



## Grading
Programming assignments are evaluative assessments, designed to assess your understanding, not to help you improve. 

We still use automatic grading for your programming assignment, but you will not be able to grade it, we will do that for you after the deadline.
However, we provide you with a pre-grading stage, in which you can write your test cases
and run them in our platform agains both **your code** and **our reference solution**.
The better your test cases are, the higher the chances you can catch a problem in the your program's behavior and fix it. 
You can do this by looking at your test cases against *our solution*. 
You can pre-grade as many times you want. 

Your test cases will be included in `user_tests.py` using `pytest`. 
We provided with a sample and all the imports you need.  

When we grade your PA, we will use a larger **hidden** test suite.  


> *More information will come during Testing module in the lectures and how to use this with ADTG.*


## Provided Files
- Three files are provided as samples:
  - `mines1.txt`: 
    - coordinate files with valid and invalid inputs for a $9\times9$ board.
  - `mines2.txt`: 
    - coordinate files with valid coordinate inputs and invalid inputs (all starting with #) for a $4\times4$ board.
  - `actions2.txt`: 
    - action file for the `mines2.txt` board for $4\times4$ board. 
    - The outcome of the actions here is the user wining the game. 


## TIMELINE
1. You received this Programming Assignment on *September 29th*. 
1. **Validating your Tests**
    - **_PreGrader_**
      - We do not provide you with a grade during pre-grading. 
      - Use ADTG to run **your test cases** against your solution and our solution in the platform.
        - You will see `[YOURS]` when running against your code and `[OURS]` when running against our code.
      - The more test cases you write, the more thoroughly your will validating your implementation and your understanding of the problem.
      - We report your test coverage of your code and ours. Ideally, should be around 90%, but anything above 80 is marked as success. _Note that pregrader does not provide a grade_ 
    - You won't be able to pre-grade after the deadline. 
1. *Automatic grading*
    - ADTG will use **our** test cases to validate your code.
    - We will trigger this once, after the deadline


## HINTS
- Carefully craft the solution for your assignment. 
- The minimum board size is $4\times4$ which is manageable to run on paper 
  - Follow the seven steps! (run one example).
  
## Restrictions
- You can **only** import these modules:
  - `random`
  - `re`
  - `typing`: `List`, `Dict`, `Tuple`


## Submission Summary:
- Your functions must be implemented on `mines.py`
- Your main program in `game.py`. We'll review this during Code Review
- Your tests must be implemented in `user_tests.py`.
- `mines.txt` and `actions.txt` can be used for your tests from file. 
  - *No other files will be uploaded to the grader*.

## Rubric
- **Automatic Testing (70%)**  
  - Passing our hidden test suite.  
- **Code Review (30%)**  
  - We will review how well you followed Python style guidelines: 
    - use type hints, docstrings, meaningful variable names (and naming conventions).  
    - some of these will also be tested during automatic tests.
  - Correct use of data structures and abstractions.  
  - Robust exception handling.  
  - Clear style, comments, and type hints.  

## Policy and Academic Misconduct
- This assessment is to be completed individually
- **No AI tools** (copilot, GPT, Claude, etc.etc.) are allowed
- We will analyze your code to detect similarities in your submissions. 
- Violations to Academic Misconduct will be reported. 
