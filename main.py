import chess 
import chess.svg
from random import randint
counter = 0
board = chess.Board(None) 

board.set_piece_at(chess.A1, chess.Piece(chess.KNIGHT, chess.WHITE))
start = chess.A1
squares_visited = ['A1']
while len(squares_visited) <= 65 and counter <= 65:
    options = board.legal_moves
    for move in options:
        helper = str(move)
        legal_goal_str = helper[2:].upper()
        if legal_goal_str not in squares_visited:
            board.push(move)
            print(f"moved like this {move}")
            squares_visited.append(legal_goal_str)
            board.turn = chess.WHITE 
            break
    counter += 1
    board_pic = chess.svg.board(board=board)
    with open(f"board{counter}.svg", "w") as f: 
        f.write(board_pic)
print(squares_visited, len(squares_visited))

marked_squares = {}
for square in squares_visited:
    marked_squares[chess.parse_square(square.lower())] = "#304ea1"

board_pic = chess.svg.board(board=board, squares=marked_squares)
with open("board_pre_random.svg", "w") as f: 
    f.write(board_pic)

chess_letters = ["A", "B", "C", "D", "E", "F", "G", "H"]
all_squares = [] 
for letter in chess_letters:
    for num in range(1, 9):
        all_squares.append(letter+str(num))

remaining_squares = [i for i in all_squares if i not in squares_visited]
print(remaining_squares)

squares_visited.sort()
while sorted(squares_visited) != sorted(all_squares):
    # print(board.legal_moves)
    length_moves = [i for i in board.legal_moves]
    random_choice = randint(0, len(length_moves))
    for index, move in enumerate(board.legal_moves):
        if index == random_choice:
            board.push(move)
            board.turn = chess.WHITE
            print(f"moved like this: {move}")
            if str(move)[2:].upper() not in squares_visited:
                squares_visited.append(str(move)[2:].upper())
                print(f"found new square: {str(move)[2:].upper()}")

marked_squares = {}
for square in squares_visited:
    marked_squares[chess.parse_square(square.lower())] = "#304ea1"

board_pic = chess.svg.board(board=board, squares=marked_squares)
with open("board_final.svg", "w") as f: 
    f.write(board_pic)