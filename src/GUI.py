import sys
import pygame
from fakes import BlokusStub  

def run_gui(board_size: int) -> None:
    pygame.init()

    cell_size = 40
    width = height = board_size * cell_size
    background_color = (255, 255, 255)
    line_color = (0, 0, 0)
    # Player 1: red, Player 2: blue
    colors = {1: (255, 0, 0), 2: (0, 0, 255)}  

    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption('Blokus Game')

    game = BlokusStub(num_players=2, size=board_size, start_positions=set())

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(background_color)

        for x in range(board_size):
            for y in range(board_size):
                rect = pygame.Rect(y * cell_size, x * cell_size, cell_size, cell_size)
                pygame.draw.rect(screen, line_color, rect, 1)
                cell = game.grid[x][y]
                if cell:
                    player, shape_kind = cell
                    pygame.draw.rect(screen, colors[player], rect)

        pygame.display.flip()

    pygame.quit()

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Usage: python3 gui.py BOARD_SIZE")
        sys.exit(1)

    board_size = int(sys.argv[1])
    run_gui(board_size)
