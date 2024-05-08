import sys
import pygame
import random
from fakes import BlokusFake
from piece import Piece
from shape_definitions import ShapeKind

CELL_SIZE = 40
BG_COLOR = (255, 255, 255)
LINE_COLOR = (0, 0, 0)
COLORS = {1: (255, 0, 0), 2: (0, 0, 255)}
PENDING_COLOR = (255, 255, 0)
PLAYED_COLOR = (128, 128, 128)


def run_gui(board_size: int, num_players, mode=None):
    pygame.init()
    pygame.font.init()
    font = pygame.font.Font(None, 36)

    width = (board_size + 4) * CELL_SIZE
    height = board_size * CELL_SIZE
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption('Blokus Game')

    #  mode of Game
    if mode == 'duo':
        start_positions = {(4, 4), (9, 9)}
        num_players = 2
    elif mode == 'mono':
        start_positions = {(5, 5)}
        num_players = 1
    else:
        start_positions = set()
        num_players = 2  # I default it to 2

    game = BlokusFake(num_players=num_players, size=board_size, start_positions=start_positions)

    current_player = 1
    pending_piece_0, pending_piece = get_random_piece(game, current_player)


    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key in [pygame.K_LEFT, pygame.K_RIGHT, pygame.K_UP, pygame.K_DOWN]:
                    pending_piece = move_pending_piece(event.key, pending_piece, game, board_size)
                elif event.key == pygame.K_RETURN:
                    try:
                        if game.maybe_place(pending_piece):
                            current_player = (current_player % num_players) + 1
                            pending_piece_0, pending_piece = get_random_piece(game, current_player)
                            if pending_piece is None:
                                print("Game Over: No pieces to place", current_player)
                                running = False
                        else:
                            print("Failed to place piece")
                    except Exception as e:
                        print(f"Error: {e}")

        screen.fill(BG_COLOR)
        draw_game_grid(screen, game.grid)
        draw_pending_piece(screen, pending_piece)
        draw_bar(screen, game, font, pending_piece_0, width - 150, 0)
        pygame.display.flip()
    pygame.quit()


def draw_game_grid(screen, grid):
    board_size = len(grid)

    for x in range(board_size):
        for y in range(board_size):
            rect = pygame.Rect(y * CELL_SIZE, x * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, LINE_COLOR, rect, 1)
            cell = grid[x][y]
            if cell:
                player, _ = cell
                pygame.draw.rect(screen, COLORS[player], rect)


def draw_pending_piece(screen, pending_piece):
    shape = pending_piece.shape
    position = pending_piece.anchor
    base_x, base_y = position

    for dx, dy in shape.squares:
        x, y = base_x + dx, base_y + dy
        rect = pygame.Rect(y * CELL_SIZE, x * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, PENDING_COLOR, rect)


def draw_bar(screen, game, font, pending_piece, start_x, start_y):
    line_height = 25
    column_width = 80  

    for player in range(1, game.num_players + 1):
        remaining_shapes = game.remaining_shapes(player)
        played_shapes = game.played_shapes(player)

        x = start_x + (player - 1) * column_width
        y = start_y
        

        for shape in remaining_shapes:
            if shape == pending_piece:
                if player == game.curr_player:
                    color = PENDING_COLOR
                else:
                    color = COLORS[player] 
            else:
                color = COLORS[player] 
            text_surface = font.render(shape.value, True, color)
            screen.blit(text_surface, (x, y))
            y += line_height
        for shape in played_shapes:
            color = PLAYED_COLOR 
            text_surface = font.render(shape.value, True, color)
            screen.blit(text_surface, (x, y))
            y += line_height

# Method to generate pending piece       
def get_random_piece(game, player) :
    available_shapes = game.remaining_shapes(player)
    if not available_shapes:
        print(f"No pieces to place for player {player}")
        return None
    shape_type = random.choice(list(available_shapes))
    shape = game.shapes[shape_type]
    mid_point = game.size // 2
    piece = Piece(shape)
    piece.set_anchor((mid_point, mid_point))
    return shape_type, piece


def move_pending_piece(key, piece, game, board_size):
    dx, dy = {
        pygame.K_LEFT: (0, -1),
        pygame.K_RIGHT: (0, 1),
        pygame.K_UP: (-1, 0),
        pygame.K_DOWN: (1, 0)
    }[key]

    if piece.anchor is None:
        print("Error: Piece does not have anchor.")
        return piece

    new_x = piece.anchor[0] + dx
    new_y = piece.anchor[1] + dy
    piece.set_anchor((new_x, new_y))
    if game.any_wall_collisions(piece):
        print("ilegal")
        piece.set_anchor((new_x-dx, new_y-dy))


    return piece


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python gui.py [BOARD_SIZE|duo|mono]")
        sys.exit(1)

    arg = sys.argv[1]
    if arg.isdigit():
        run_gui(int(arg), num_players=2)
    elif arg == 'duo':
        run_gui(14, num_players=2, mode=arg)
    elif arg == 'mono':
        run_gui(14, num_players=1, mode=arg)
    else:
        print("Invalid argument.")
