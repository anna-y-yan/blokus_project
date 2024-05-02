import sys
import pygame
from fakes import BlokusStub  

def run_gui(board_size: int) -> None:
    pygame.init()

    CELL_SIZE = 40
    BG_COLOR = (255, 255, 255)
    LINE_COLOR = (0, 0, 0)
    # Player 1: red, Player 2: blue
    COLORS = {1: (255, 0, 0), 2: (0, 0, 255)}

    width = height = board_size * CELL_SIZE  
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption('Blokus')

    game = BlokusStub(num_players=2, size=board_size, start_positions=set())

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(BG_COLOR)

        for x in range(board_size):
            for y in range(board_size):
                rect = pygame.Rect(y * CELL_SIZE, x * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, LINE_COLOR, rect, 1)
                cell = game.grid[x][y]
                if cell:
                    player, shape_kind = cell
                    pygame.draw.rect(screen, COLORS[player], rect)

        pygame.display.flip()

    pygame.quit()

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("board size error")
        sys.exit(1)

    board_size = int(sys.argv[1])
    run_gui(board_size)
