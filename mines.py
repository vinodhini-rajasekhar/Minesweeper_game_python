"""
Minesweeper core logic implementation for Programming Assignment.
This module contains all the functions required to manage the game state.
"""

import re
import random
from typing import Optional, Tuple

# Writing a Helper function to create a empty board
def initialize_empty_board(board_height: int, board_width: int) -> list[list[dict]]:
    """
    Helper function to create a empty board
    """
    if not isinstance(board_height,int):
        raise ValueError("Invalid board height type")
    if not isinstance(board_width,int):
        raise ValueError("Invalid board width type")
    if board_height < 4 or board_width < 4:
        raise ValueError("Minimum board size is 4 by 4")
    if board_height > 50 or board_width > 26:
        raise ValueError("Maximum board size is 50 by 26") 
    return [
        [
            {
                
                
                'mine': False,
                'hidden': True,
                'marked': False,
                'display': 0
            } for column in range(board_width)
        ] for row in range(board_height)
    ]

#Writing a helper function to place mines and count the adjacent mine rows
def setup_mines(mine_coordinates:list[Tuple[int, int]], board_height: int,  board_width: int, board:list[list[dict]])-> list[list[dict]]:
    """
    Helper function to place mines and count the adjacent mine rows
    """
    if not mine_coordinates:
        raise ValueError("Mine coordinates cannot be empty")
    for row, col in mine_coordinates:
     if not (0 <= row < board_height and 0 <= col < board_width):
        raise ValueError(f"Mine coordinates are out of bounds: ({row+1},{chr(col+65)})")
    for row, col in mine_coordinates:
        board[row][col]["mine"]= True
    
    # Am writing the vectors direction from a fixed cell covering top,down,left, right and all diagonals
    direction_vector = [(0,-1), (0,1), (-1,-1), (-1,0), (-1,1), (1,-1), (1,0), (1,1)]
   
    for row in range(board_height):
     for col in range(board_width):
        if not board[row][col]["mine"]:
            count = 0
            for row_change, column_change in direction_vector:
                new_row, new_col = row + row_change, col + column_change
                is_valid_row = (new_row >= 0) and (new_row < board_height)
                is_valid_col = (new_col >= 0) and (new_col < board_width)
                if is_valid_row and is_valid_col:
                 if board[new_row][new_col]["mine"]:
                    count += 1
            board[row][col]["display"] = count
    return board

#writing a helper function to parse a given file
def parse_file(filename:str)->list[tuple[int, int]]:
    """
    #writing a helper function to parse a given file
    """

    mine_coordinates = []
    mine_coord_pattern = re.compile(r'\(\s*(\d+)\s*,\s*([A-Za-z])\s*\)')
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                clean_line = line.strip()
                if not clean_line:
                    continue

                matched_line = mine_coord_pattern.match(clean_line)
                if matched_line:

                    # update the mine_coordinates here
                    row = int(matched_line.group(1)) - 1
                    col = ord(matched_line.group(2).upper()) - ord('A')
                    mine_coordinates.append((row, col))
                
    except Exception as e:
            raise ValueError(f"Error occured while parsing file {filename}: {str(e)}")
        
    return mine_coordinates

# Writing helper function to setup a cell with appropriate mapping
def setup_cell(board:list[list[dict]], row:int, col:str)->dict:
    """
    Writing helper function to setup a cell with appropriate mapping
    """
    validate_board_dimensions(board)
    if not isinstance(row,int) :
        raise ValueError("Invalid type for row")
    if not isinstance(col,str) or len(col) != 1 or not col.isalpha():
            raise ValueError("Invalid type for col")
            

    try: 
        mapped_row = row - 1
    except ValueError: 
        raise ValueError("Invalid row value")
    mapped_col = ord(col.upper()) - ord('A')
    
    
    
    if not (0 <= mapped_row < len(board) and 0 <= mapped_col < len(board[0])):
        raise ValueError("Coordinate out of bounds")
    cell = board[mapped_row][mapped_col]
    return cell

def initialize_board_random(board_height: int, board_width: int, mine_count: int, seed:Optional[int]=None)->list[list[dict]]:
    """
    Creates a new Height times Width board with random mines

    Arguments:
            board_height (int): Height of the board.
            board_width (int): Width of the board.
            mine_count (int): Total number of mines 
            seed (Optional[int]): Seed for the random number generator

        Returns:
            Board: Game board intialised with random number.
        """
    if not isinstance(mine_count,int):
        raise ValueError("Invalid mine count type")
    if mine_count < 5:
        raise ValueError("There must be at least 5 mines in the board")

    if seed is not None:
            random.seed(seed)
    board=[]
    board = initialize_empty_board(board_height,board_width)

    # The total mines should not exceed or equal to the board capacity
    if mine_count >= (board_height*board_width):
        raise ValueError("Total mines should not exceed or equal the board capacity Of height * width")    
    
    grid_positions= [(row,col) for row in range(board_height) for col in range(board_width)]
    mine_coordinates= random.sample(grid_positions,mine_count)
    return setup_mines(mine_coordinates, board_height,  board_width, board)


def initialize_board_file(board_height: int , board_width: int, filename:str)->list[list[dict]]:
     """
     Creates a new Height times Width board with mines coordinates fed from a file

     Arguments:
        board_height (int): The height of the board.
        board_width (int): The width of the board.
        filename (str):  Text file with mine coordinates.

    Returns:
        Board: Initialized game board.
     """
     board=[]
     board = initialize_empty_board(board_height,board_width)
     mine_coordinates=parse_file(filename)
     in_bounds = [(row,col) for (row,col) in mine_coordinates if 0 <= row < board_height and 0 <= col < board_width]
     unique_mines = []
     seen = set()
     for pos in in_bounds:
            if pos not in seen:
                unique_mines.append(pos)
                seen.add(pos)
     if len(unique_mines) < 5:
        raise ValueError("File must contain at least 5 valid mine coordinates")
     board= setup_mines(unique_mines, board_height, board_width, board)
     return board
     



def validate_board_dimensions(board: list[list[dict]])->bool:
    """
    Validate that the argument is a proper 2D board; raises ValueError if not.

    Arguments:
    board (list[list[dict]])-> Board with rows and columns for the game

    Returns:
    Returns True if the dimensions are validated

    """

    if not isinstance(board,list):
        raise ValueError("Invalid board type")
    if len(board)==0:
        raise ValueError("Length of board cannot be empty")
    for row in board:
        if not isinstance(row,list):
            raise ValueError("Invalid row type")
        if len(row)==0:
            raise ValueError("Width of board cannot be empty")
    
    list_length = [len(sublist) for sublist in board]
    unique_set = set(list_length)
    if not len(unique_set)==1:
        raise ValueError("All rows should have same length ")

    board_height = len(board)
    board_width = len(board[0])
    if board_height < 4 or board_width < 4:
        raise ValueError("Minimum board size is 4 by 4")
    if board_height > 50 or board_width > 26:
        raise ValueError("Maximum board size is 50 by 26")  
    return True


def display_board(board:list[list[dict]])->str:
    """
    Displays a string representing the board

    Arguments:
        board (list[list[dict]]): Game board

    Returns:
        str: Returns a string representing the board
    """
    validate_board_dimensions(board)
    board_height = len(board)
    board_width = len(board[0])
    board_str = [[' o |' for _ in range(board_width+1)]for _ in range(board_height+1)]
    board_str[0][0] = '|---|'
    for row in range(board_height):
        board_str[row+1][0] = '|00'+str(row+1)+'|'
    for col in range(board_width):
        board_str[0][col+1] = ' '+chr(col + ord('A')) + ' |'

    for row in range(board_height):
        for col in range(board_width):
            if not board[row][col]['hidden'] and not board[row][col]['marked'] :
                if board[row][col]['display'] == 0:
                    board_str[row+1][col+1] = '   |'
                else:
                    board_str[row+1][col+1] = ' ' + \
                        str(board[row][col]['display'])+' |'

            if board[row][col]['marked']:
                board_str[row+1][col+1] = ' @ |'

    single_string = '\n'.join(' '.join(row_cells) for row_cells in board_str)

    # display the board
    return single_string


def visit(board: list[list[dict]], row:int, col:str)->list[list[dict]]:
    """
    Visits a cell. If there is no mine, then you need to take the actions to mark that cell as visited.

    Arguments:
        board (list[list[dict]]): The game board.
        row (int):  Row of the cell to visit.
        col (str): Column of the cell to visit.
    """

    mapped_cell = setup_cell(board, row, col)
    if not mapped_cell['hidden']:
        raise ValueError("Cell already visited")
    elif mapped_cell['mine']:
        raise RuntimeError("BOOM! GAME OVER!")
    else:
        mapped_cell['hidden'] = False
        mapped_cell['marked'] = False
        
        return board


def change_mark(board: list[list[dict]], row:int, col:str)->list[list[dict]]:
        """
        Toggle mark/flag on a cell.

        Arguments:
            board (Board): game board.
            row (int): row of the cell to mark.
            col (str): column of the cell to mark.
        """
        mapped_cell = setup_cell(board, row, col)
        if not mapped_cell['hidden'] and not mapped_cell['marked']:
           raise ValueError("Cell already visited")
        mapped_cell['marked'] = not mapped_cell['marked']
        mapped_cell['hidden'] = not mapped_cell['hidden']
        
        return board 


def validate_game(board: list[list[dict]])->str:
    """
    Determine win/lose conditions. This will be the end of the game.

    Arguments:
        board (Board): Game board

    Returns:
        str: Return "YOU WIN!!!" if all win conditions are met.
    """
    validate_board_dimensions(board)
    board_height = len(board)
    board_width = len(board[0])
    for row in range(board_height):
        for col in range(board_width):

            if board[row][col]['hidden'] and not board[row][col]['marked']:
                raise RuntimeError("User Defeated")

            if not board[row][col]['mine'] and board[row][col]['marked']:
                user_row = row + 1
                user_col = chr(ord('A') + col)
                raise RuntimeError(f"USER LOST-Not a mine at {user_row},{user_col}.")
    return "YOU WIN!!!"


    
def actions_from_file(board: list[list[dict]], filename:str)->list[list[dict]]:

    """
    Applies a actions from a file to the board.

    Arguments:
        board (Board): Game board
        filename (str): File name
    """
    with open(filename, 'r', encoding='utf-8') as f:
        lines = [ln.rstrip('\n') for ln in f.readlines()]
    if len(lines) % 2 != 0:
        raise RuntimeError("Invalid actions file format")
    coord_re = re.compile(r'\(\s*(\d+)\s*,\s*([A-Za-z])\s*\)')
    for i in range(0, len(lines), 2):
        action = lines[i].strip()
        coord_line = lines[i + 1].strip()

        if action not in ('V', 'M'):
            raise RuntimeError("Invalid action in file; expected 'V' or 'M'")
        matched = coord_re.fullmatch(coord_line)
        if not matched:
            raise RuntimeError("Invalid coordinate format")
        if matched.group(1) and matched.group(2):
            row_str, col_str = matched.group(1), matched.group(2).upper()
            if not isinstance(row_str,str) or not row_str.isnumeric():
                raise ValueError("Invalid row in coordinate")
            if not isinstance(col_str,str) or len(col_str) != 1 or not col_str.isalpha():
                    raise ValueError("Invalid col in coordinate")     
            try: 
                row = int(row_str) - 1
            except ValueError: 
                raise ValueError("Invalid row value")
            col = ord(col_str.upper()) - ord('A')
            height = len(board)
            width = len(board[0])
            if not (0 <= row < height or  0<= col < width):
                raise RuntimeError("Coordinate out of bounds")
            if action == 'V':
                board = visit(board, int(row_str), col_str) 
            else:  
                board = change_mark(board, int(row_str), col_str)

    return board
