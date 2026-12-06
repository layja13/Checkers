import pygame
from constants import ROWS, COLS, SQUARE_SIZE, LAVENDER, PURPLE, VIOLET, PLUM, DARK_ORCHID
from pieces import Piece

class Board:
    def __init__(self):
        self.board = []
        self.num_first_player_pieces = self.num_second_player_pieces = 12
        self.num_first_player_kings = self.num_second_player_kings = 0

    def set_board_and_pieces_abstract(self):
        for row in range(ROWS):
            self.board.append([])
            for col in range(COLS):
                if col % 2 == (row + 1) % 2:
                    if row < 3:
                        self.board[row].append(Piece(row, col, VIOLET))
                    elif row > 4:
                        self.board[row].append(Piece(row, col, LAVENDER))

                    else:
                        self.board[row].append(0)
                else:
                    self.board[row].append(0)

    def show_board_abstract(self):
        for row in range(ROWS):
            layer = []
            for col in range(COLS):
                piece = self.board[row][col]
                if piece != 0:
                    layer.append(piece.color)
                else:
                    layer.append(0)
            print(layer)

                    

    def set_board_and_pieces(self, game):
        self.set_board_and_pieces_abstract()
        #self.show_board_abstract()

        # SETTING BOARD
        game.fill(LAVENDER)
        for row in range(ROWS):
            for col in range(row % 2, COLS, 2):
                pygame.draw.rect(game, DARK_ORCHID, (row*SQUARE_SIZE, col*SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

        # SETTING PIECES
        for row in range(ROWS):
            for col in range(COLS):
                #print("col:", col)
                #print("row:", row)
                piece = self.board[row][col]
                if self.board[row][col] != 0:
                    piece.set_piece(game)



