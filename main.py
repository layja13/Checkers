import pygame
from constants import WITH, HEIGHT, FPS
from board import Board

pygame.init()
game = pygame.display.set_mode((WITH, HEIGHT))
pygame.display.set_caption("Checkers")
clock = pygame.time.Clock()
game_on = True

board = Board()
board.set_board_and_pieces(game)

while game_on:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_on = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            pass
        
    pygame.display.update()
    #clock.tick(FPS)
    #pygame.display.update()


pygame.quit()

