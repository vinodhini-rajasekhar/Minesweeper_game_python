"""This file should include YOUR Tests for PA."""
# We will let you run your tests against our code
# for you to verify that your tests work. 
# However, if your tests are not comprehensive, you will not gain much. 
#
# This will also be reviewed during code review. 
# You can run this with pytest user_tests.py
#
import pytest

from mines import validate_board_dimensions,initialize_board_random,initialize_board_file,display_board,visit,change_mark,validate_game,actions_from_file

#Do not modify the lines about this.

#################################################################

def test_case_001()->None:
    '''test case 1: tests a valid board'''
    answer = initialize_board_random(6,6,10)
    assert len(answer) == 6, "There number of rows is not correct. Expected 4"
    assert len(answer[0]) == 6, "There number of columns is not correct. Expected 4"

#################################################################
def test_case_002()->None:
    '''test case 2: expected error as height is not correct'''
    with pytest.raises(ValueError):
        initialize_board_random(3,4,10)

#################################################################
def test_case_003()->None:
    '''test case 3: expected error as width is not correct'''
    with pytest.raises(ValueError):
        initialize_board_random(4,3,5)

#################################################################
def test_case_004()->None:
    '''test case 4: test board dimensions validation ok'''
    board = initialize_board_random(5, 5, 8)
    assert validate_board_dimensions(board) == True

#################################################################
def test_case_005()->None:
    '''test case 5: invalid dimensions for the board'''
    with pytest.raises(ValueError):
        validate_board_dimensions("list_string_check")
    with pytest.raises(ValueError):
        validate_board_dimensions([[1,2,3], 5, 6])
    board = [[{'a':0}], [{'a':1}, {'a':2}]]
    with pytest.raises(ValueError):
        validate_board_dimensions(board)

#################################################################
def test_case_006()->None:
    '''test case 6: test the 2D array list of the board '''
    board = initialize_board_random(4, 4, 9)
    output = display_board(board)
    assert isinstance(output, str)
    assert "|---|" in output

#################################################################
def test_case_007()->None:
    '''test case 7: visit a cell of the board'''
    board = initialize_board_random(5, 5, 8)
    for i in range(5):
        for j in range(5):
            if not board[i][j]['mine']:
                row = i+1
                col = chr(ord('A') + j)
                board = visit(board, row, str(col))
                assert board[i][j]['hidden'] == False
                assert board[i][j]['marked'] == False
                return

#################################################################
def test_case_008()->None:
    '''test case 8: visit mine cell raises RuntimeError'''
    board = initialize_board_random(8, 8, 7)
    for i in range(8):
        for j in range(8):
            if board[i][j]['mine']:
                row = i+1
                col = chr(ord('A') + j)
                with pytest.raises(RuntimeError, match="BOOM! GAME OVER!"):
                    visit(board, row, str(col))
                return

#################################################################
def test_case_009()->None:
    '''test case 9: visit already visited cell raises ValueError'''
    board = initialize_board_random(6, 4, 7)
    for i in range(6):
        for j in range(4):
            if not board[i][j]['mine']:
                board = visit(board, (i+1), str(chr(ord("A")+j)))            
                with pytest.raises(ValueError, match="Cell already visited"):
                    visit(board, (i+1), str(chr(ord("A")+j)))
                return

#################################################################
def test_case_010()->None:
    '''test case 10: check if change_mark toggles a cell'''
    board = initialize_board_random(4, 7, 7)
    row = 2
    col = "C"
    board = change_mark(board, row, col)
    assert board[1][ord(col)-ord("A")]['marked'] == True
    board = change_mark(board, row, col)
    assert board[1][ord(col)-ord("A")]['marked'] == False

#################################################################
def test_case_011()->None:
    '''test case 11: change_mark on visited cells'''
    board = initialize_board_random(6, 4, 10)
    for i in range(6):
        for j in range(4):
            if board[i][j]['hidden'] and not board[i][j]['mine']:
               board = visit(board, (i+1), str(chr(ord("A")+j))) 
               with pytest.raises(ValueError):
                   change_mark(board, (i+1), str(chr(ord("A")+j)))
               return

#################################################################
def test_case_012()->None:
    '''test case 12: Simulating a user WIN situations'''
    board = initialize_board_random(8, 7, 7)
    for i in range(8):
        for j in range(7):
            if board[i][j]['hidden'] and not board[i][j]['mine']:
                board = visit(board, (i+1), str(chr(ord("A")+j)))
            
            if board[i][j]['hidden'] and  board[i][j]['mine']:
                board = change_mark(board, (i+1), str(chr(ord("A")+j)))

    assert validate_game(board) == "YOU WIN!!!"

#################################################################
def test_case_013()->None:
    '''test case 13: When cells are not visited, does the validate_game catch it ?'''
    board = initialize_board_random(4, 4, 7)
    with pytest.raises(RuntimeError, match="User Defeated"):
        validate_game(board)

#################################################################
def test_case_014()->None:
    '''test case 14: When cells are incorrectly marked, does the validate_game catch it ? '''
    board = initialize_board_random(6, 6, 6)
    for i in range(6):
        for j in range(6):
            if board[i][j]['mine']:
                board = change_mark(board, (i+1), str(chr(ord("A")+j)))

            if not board[i][j]['mine']:
                board = change_mark(board, (i+1), str(chr(ord("A")+j)))
        else:
            continue
        
    with pytest.raises(RuntimeError, match="USER LOST-Not a mine"):
        validate_game(board)

#################################################################
def test_case_015()->None:
    '''test case 15: checking the actions from the file '''
    board = initialize_board_file(7, 8, 'mines2.txt')
    board2 = actions_from_file(board, "actions2.txt")
    assert (not board2[0][3]['hidden'] and not board2[0][3]['marked']) == True
    assert (not board2[0][0]['hidden'] and board2[0][0]['marked']) == True
    assert (not board2[2][1]['hidden'] and not board2[2][1]['marked']) == True

#################################################################
def test_case_016()->None:
    '''test case 16: flagging the odd lines from actions file'''
    board = initialize_board_random(5, 5, 7)
    with open('mines.txt', 'w', encoding='utf-8') as f:
        f.write("M\n")
        f.write("(1,A)\n")
        f.write("V\n")        
        f.write("(1,B)\n")
        f.write("V\n")
    with pytest.raises(RuntimeError, match="Invalid actions file format"):
        actions_from_file(board, "mines.txt")

#################################################################
def test_case_017()->None:
    '''test case 17: wrong action letters from the file'''
    board = initialize_board_random(6, 6, 7)
    invalid_actions = ['D\n', '(1,A)\n']
    with open('actions.txt', 'w', encoding='utf-8') as f:
        f.writelines(invalid_actions)
    with pytest.raises(RuntimeError, match="Invalid action in file"):
        actions_from_file(board, "actions.txt")

#################################################################
def test_case_018()->None:
    '''test case 18: wrong coordinates from the file '''
    board = initialize_board_random(7, 7, 5)
    invalid_actions = ['V\n', '(A,A)\n']
    with open('actions.txt', 'w', encoding='utf-8') as f:
        f.writelines(invalid_actions)
    with pytest.raises(RuntimeError, match="Invalid coordinate format"):
        actions_from_file(board, "actions.txt")

#################################################################
def test_case_019()->None:
    '''test case 19: too many mines in the initialization '''
    with pytest.raises(ValueError):
        initialize_board_random(5, 5, 26)

#################################################################
def test_case_020()->None:
    '''test case 20: less mines in the initialization '''
    with pytest.raises(ValueError):
        initialize_board_random(4, 4, 4)

#################################################################
def test_case_021()->None:
    '''test case 21: checking the maximum board size'''
    board = initialize_board_random(50, 26, 100)
    assert len(board) == 50
    assert len(board[0]) == 26

#################################################################
def test_case_022()->None:
    '''test case 22: invalid data types for the board_height and board_width'''
    with pytest.raises(ValueError):
        initialize_board_random(5, '6', 10)
    with pytest.raises(ValueError):
        initialize_board_random('5', 5, 10)

#################################################################
def test_case_023()->None:
    '''test case 23: Validating the board dimensions'''
    board = initialize_board_random(6, 6, 10)
    assert validate_board_dimensions(board)
    
#################################################################
def test_case_024()->None:
    '''test case 24: Initializing from a non-existing filename'''
    with pytest.raises(ValueError):
        initialize_board_file(4, 4, "no_such_file.txt")

#################################################################
def test_case_025()->None:
    '''test case 25: checking the input type for display_board'''
    with pytest.raises(ValueError):
        display_board("not a board")

#################################################################
def test_case_026()->None:
    '''test case 26: visit with out of bounds coordinates'''
    board = initialize_board_random(4, 4, 7)
    with pytest.raises(ValueError):
        visit(board, 5, "A")
    with pytest.raises(ValueError):
        visit(board, 1, "Z")

#################################################################
def test_case_027()->None:
    '''test case 27: change_mark marks and unmarks'''
    board = initialize_board_random(4, 4, 7)
    board = change_mark(board, 2, "B")
    assert board[1][1]['marked'] == True
    board = change_mark(board, 2, "B")
    assert board[1][1]['marked'] == False

#################################################################
def test_case_028()->None:
    '''test case 28: out of bounds of the change_mark function'''
    board = initialize_board_random(4, 4, 7)
    with pytest.raises(ValueError):
        change_mark(board, 10, 'C')
    with pytest.raises(ValueError):
        change_mark(board, 2, "Z")

#################################################################
def test_case_029()->None:
    '''test case 29: simulating a WIN case '''
    board = initialize_board_random(4, 4, 7)
    for i in range(4):
        for j in range(4):
            if not board[i][j]["mine"]:
                board = visit(board, (i+1), str(chr(ord("A") + j)))
            if board[i][j]["mine"]:
                board = change_mark(board, (i+1), str(chr(ord("A") + j)))
                                
    result = validate_game(board)
    assert result == "YOU WIN!!!"

#################################################################
def test_case_030()->None:
    '''test case 30: validating the board structure '''
    rows, cols, mines = 5, 8, 10
    board = initialize_board_random(rows, cols, mines)
    assert isinstance(board, list)
    assert all(isinstance(row, list) for row in board)
    assert len(board) == rows
    assert all(len(row) == cols for row in board)

#################################################################
def test_case_031()->None:
    '''test case 31: Checking for the lowest board size'''
    board = initialize_board_random(4, 4, 5)
    assert len(board) == 4
    assert len(board[0]) == 4

#################################################################
def test_case_032()->None:
    '''test case 32: Checking if the number of mines less than 5 in mines.txt'''
    with open('mines.txt', 'w', encoding='utf-8') as f:
        f.write("(1,A)\n")
        f.write("(2,B)\n")
    with pytest.raises(ValueError):
        initialize_board_file(5, 5, 'mines.txt')

#################################################################
def test_case_033()->None:
    '''test case 33: visit with invalid row format'''
    board = initialize_board_random(5, 5, 5)
    with pytest.raises(ValueError):
        visit(board, 0, "A") 

#################################################################
def test_case_034()->None:
    '''test case 34: change_mark with invalid column format'''
    board = initialize_board_random(5, 5, 5)
    with pytest.raises(ValueError):
        change_mark(board,1, "123") 

#################################################################
def test_case_035()->None:
    '''test case 35: Reading out of bound coordinates from the actions file '''
    board = initialize_board_random(5, 5, 5)    
    with open('mines.txt', 'w', encoding='utf-8') as f:
        f.write("V\n")
        f.write("(10,Z)\n") 
    
    with pytest.raises(RuntimeError, match="Coordinate out of bounds"):
        actions_from_file(board, "mines.txt")

#################################################################
def test_case_036()->None:
    '''test case 36: Checking if the game result detects the hidden cells of the board'''
    board = initialize_board_random(4, 4, 5)
    visited_count = 0
    for i in range(4):
        for j in range(4):
            if not board[i][j]["mine"] and visited_count < 3:
                board = visit(board, (i+1), str(chr(ord("A") + j)))
                visited_count += 1
    with pytest.raises(RuntimeError, match="User Defeated"):
        validate_game(board)

#################################################################
def test_case_037()->None:
    '''test case 37: Testing if marking of the cells are reflected'''
    board = initialize_board_random(4, 4, 5)
    change_mark(board,1, "A")
    change_mark(board,2, "B")
    output = display_board(board)
    assert isinstance(output, str)
    assert "@" in output 

#################################################################
def test_case_038()->None:
    '''test case 38: reproducibility for different seed initialization of the game '''
    board1 = initialize_board_random(5, 5, 5, seed=42)
    board2 = initialize_board_random(5, 5, 5, seed=42)    
    for i in range(5):
        for j in range(5):
            assert board1[i][j]['mine'] == board2[i][j]['mine']

#################################################################
def test_case_039()->None:
    '''test case 39: visit all non-mine sites and mark the mine sites to create a WIN situation'''
    board = initialize_board_random(4, 4, 6)  
    for i in range(4):
        for j in range(4):
            if not board[i][j]['mine']:
                board = visit(board, (i+1), str(chr(ord('A') + j)))
            else:
                board = change_mark(board, (i+1), str(chr(ord('A') + j)))
    result = validate_game(board)
    assert result == "YOU WIN!!!"

