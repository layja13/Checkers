import pygame
from constants import NAVY, RADIOUS, OUTLINE, SQUARE_SIZE

class Piece:
    def __init__(self, row, col, color):
        self.row = row
        self.col = col
        self.x = 0
        self.y = 0
        self.color = color
        self.king = False
        #self.image = pass

        if self.color == NAVY:
            self.direction = 1
        else:
            self.direction = -1


    def make_king(self):
        self.king = True

    def calc_position(self):
        self.y = SQUARE_SIZE * self.row + SQUARE_SIZE // 2 
        self.x = SQUARE_SIZE * self.col + SQUARE_SIZE // 2 

    def set_piece(self, game):
        self.calc_position()
        #print(f"x: {self.x}")
        #print(f"y: {self.y}")
        pygame.draw.circle(game, NAVY, (self.x, self.y), RADIOUS + OUTLINE)
        pygame.draw.circle(game, self.color, (self.x, self.y), RADIOUS)
        


    