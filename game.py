"""
This module implements your main program.
We will grade this manually.
"""

from mines import *


def setup_game()->Optional[list[list[dict]]]:
    """
    Set up a Minesweeper game board based on user input.
    Returns:
        Optional[list[list[dict]]]: The initialized game board if successful, 
        None if user quits during setup.
    """
    while True:
        setup_choice = input(f"Input \n R: for Random board setup generation \n or \n F: for board setup from file \n Q: quit the setup? ").upper()
        if setup_choice == 'R':
            try:
                while True:
                    board_height = int(
                        input(f"Enter the height of the board in the range of 4 to 50: "))

                    print(board_height)
                    if board_height > 3 and board_height < 51:
                        break
                    else:
                        print("Out of Range. Please enter again")

                while True:
                    board_width = int(
                        input(f"Enter the width of the board in the range of 4 to 26: "))
                    if board_width > 3 and board_width < 27:
                        break
                    else:
                        print("Out of Range. Please enter again")

                while True:
                    mine_count = int(input(
                        f"Enter number of mines (at least 5 mines) which will be placed randomly on the board: \n "))

                    if mine_count > 4 and mine_count < board_width*board_height:
                        break
                    else:
                        print("Out of Range. Please enter again")

                return initialize_board_random(board_height, board_width, mine_count)
            except ValueError as error:
                print(f"User Input Error: {error}. Please provide correct inputs again.")

        elif setup_choice == 'F':
            try:
                board_height = int(
                    input(f"Enter the height of the board in the range of 4 to 50: "))
                board_width = int(
                    input(f"Enter the width of the board in the range of 4 to 26: "))
                filename = input(
                    f"Enter the filename present in the current working directory for mine locations (Ex: mines2.txt) : \n")
                return initialize_board_file(board_height, board_width, filename)
            except ValueError as error:
                print(f"User Input Error: {
                      error}. Please provide correct inputs again.")

        elif setup_choice == 'Q':
            print("You are quitting the game now! Sorry to see you LEAVE")
            exit()
        else:
            print("Enter the correct choice for setting up the board")


def play_game() -> None:
    """
    Main game loop for Minesweeper.
    The loop continues until the player wins, loses or quits the game.
    
    Returns:
        None
    """

    board = setup_game()
    print(display_board(board))

    while True:
        action = input(
            "Enter action (V=visit, M=mark, D=Done, Q=quit):").upper()
        if action == 'V':
            try:
                print("Step on  Tile or visit a tile")

                row = (input(f"Enter the row coordinate of the board: "))
                col = (input(f"Enter the column coordinate of the board: "))
                visit(board, int(row), col)
                print(display_board(board))
                continue
            except ValueError as error:
                print(f"User Input Error: {
                      error}. Please provide correct inputs again.")

        elif action == 'M':
            try:
                print("Mark/Flag on tile ")

                row = (input(f"Enter the row coordinate of the board: "))
                col = (input(f"Enter the column coordinate of the board: "))
                change_mark(board, int(row), col)
                print(display_board(board))
                continue                

            except ValueError as error:
                print(f"User Input Error: {
                      error}. Please provide correct inputs again.")

        elif action == 'D':
            if board:
                print("Evaluating the game result")
                print(validate_game(board))
                break
        elif action == 'Q':
            print("Quitting the game result")
            break

        else:
            print("Enter the correct choice for setting up the board")


if __name__ == "__main__":
    play_game()

