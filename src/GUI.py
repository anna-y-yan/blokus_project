import sys
import pygame
import random
from fakes import BlokusFake
from piece import Piece  # Assuming this is updated to your BlokusFake class

CELL_SIZE = 40
BG_COLOR = (255, 255, 255)
LINE_COLOR = (0, 0, 0)
COLORS = {1: (255, 0, 0), 2: (0, 0, 255)}  # Player colors
HIGHLIGHT_COLOR = (255, 255, 0)  # Highlight for the pending piece

def run_gui(board_size: int, num_players=2, mode=None):
    pygame.init()
    width = height = board_size * CELL_SIZE
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption('Blokus Game')

    # Determine start positions based on mode
    if mode == 'duo':
        start_positions = {(0, 0), (board_size - 1, board_size - 1)}
    elif mode == 'mono':
        start_positions = {(0, 0)}
    else:
        start_positions = set()

    game = BlokusFake(num_players=num_players, size=board_size, start_positions=start_positions)
    
    current_player = 1  # Start with player 1
    pending_piece = get_random_piece(game, current_player)  # Initialize pending piece

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_LEFT:
                    pending_piece = move_pending_piece(pygame.K_LEFT, pending_piece, game, board_size)
                elif event.key == pygame.K_RIGHT:
                    pending_piece = move_pending_piece(pygame.K_RIGHT, pending_piece, game, board_size)
                elif event.key == pygame.K_UP:
                    pending_piece = move_pending_piece(pygame.K_UP, pending_piece, game, board_size)
                elif event.key == pygame.K_DOWN:
                    pending_piece = move_pending_piece(pygame.K_DOWN, pending_piece, game, board_size)
                elif event.key == pygame.K_RETURN:
                    try:
                        if game.maybe_place(pending_piece):
                            current_player = (current_player % num_players) + 1  # Move to the next player
                            pending_piece = get_random_piece(game, current_player)
                            if pending_piece is None:
                                print("Game Over or Error: No pieces left for player", current_player)
                                running = False
                        else:
                            print("Failed to place piece")
                    except Exception as e:
                        print(f"Error while placing piece: {e}")

        screen.fill(BG_COLOR)
        draw_game_grid(screen, game.grid)
        draw_pending_piece(screen, pending_piece)
        pygame.display.flip()

    pygame.quit()


def draw_game_grid(screen, grid):
    """
    Draw the Blokus game grid on the provided screen.

    :param screen: The pygame screen surface to draw onto.
    :param grid: A 2D array representing the game board state.
    """
    board_size = len(grid)

    for x in range(board_size):
        for y in range(board_size):
            rect = pygame.Rect(y * CELL_SIZE, x * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, LINE_COLOR, rect, 1)  # Draw the grid lines

            # If a cell is occupied, fill it with the corresponding player's color
            cell = grid[x][y]
            if cell:
                player, _ = cell
                pygame.draw.rect(screen, COLORS[player], rect)


def get_random_piece(game,player):
    available_shapes = game.remaining_shapes(player)
    if not available_shapes:
        print(f"No remaining shapes for player {player}")
        return None
    shape_type = random.choice(list(available_shapes))
    shape = game.shapes[shape_type]
    mid_point = game.size // 2
    piece = Piece(shape)  # Create the piece without setting the anchor
    piece.set_anchor((mid_point, mid_point))  # Set the anchor
    return piece





def move_pending_piece(key, piece, game, board_size):
    """Move the pending piece on the board based on arrow key input."""
    dx, dy = {pygame.K_LEFT: (0, -1), pygame.K_RIGHT: (0, 1),
              pygame.K_UP: (-1, 0), pygame.K_DOWN: (1, 0)}[key]
    if piece.anchor is None:
        print("Error: Piece does not have an anchor set.")
        return piece  # Return the piece unchanged if no anchor is set

    # Update the piece's anchor
    new_x = piece.anchor[0] + dx
    new_y = piece.anchor[1] + dy

    # Check boundaries
    if 0 <= new_x < board_size and 0 <= new_y < board_size:
        piece.set_anchor((new_x, new_y))

    return piece



def draw_board(screen, game):
    for x in range(game.size):
        for y in range(game.size):
            rect = pygame.Rect(y * CELL_SIZE, x * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, LINE_COLOR, rect, 1)
            if game.grid[x][y]:
                player, _ = game.grid[x][y]
                pygame.draw.rect(screen, COLORS[player], rect)

def draw_pending_piece(screen, pending_piece):
    """
    Draw the pending piece on the board using its shape and position attributes.

    :param screen: The Pygame screen to draw on.
    :param pending_piece: The Piece object to draw.
    """
    # Access the shape and position directly from the Piece object
    shape = pending_piece.shape  # Assuming Piece has an attribute `shape`
    position = pending_piece.anchor  # Assuming Piece has an attribute `anchor` that stores the position

    # Now draw the piece based on its shape and position
    base_x, base_y = position
    for dx, dy in shape.squares:  # Assuming the shape has a `squares` attribute that gives relative positions
        # Calculate absolute positions on the grid
        x, y = base_x + dx, base_y + dy
        rect = pygame.Rect(y * CELL_SIZE, x * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, HIGHLIGHT_COLOR, rect)  # Highlight color for the pending piece



# Example function to attempt to place the pending piece on the board
def attempt_place_piece(game, pending_piece, player):
    if game.place_piece(pending_piece):
        return get_random_piece(game, player)
    return pending_piece

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python gui.py [BOARD_SIZE|duo|mono]")
        sys.exit(1)

    arg = sys.argv[1]
    if arg.isdigit():
        run_gui(int(arg))
    elif arg in ['duo', 'mono']:
        run_gui(14, mode=arg)
    else:
        print("Invalid argument.")
