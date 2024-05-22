import sys
import pygame
import random
import click
import string
from blokus import Blokus
from piece import Piece
from shape_definitions import ShapeKind
from typing import Optional

CELL_SIZE = 40
BG_COLOR = (255, 255, 255)
LINE_COLOR = (0, 0, 0)
COLORS = {
    1: (255, 0, 0),    # Red
    2: (0, 0, 255),    # Blue
    3: (0, 255, 0),    # Green
    4: (255, 165, 0)   # Orange
}
START_COLORS = (211, 211, 211)
PENDING_COLOR = (255, 255, 0)
PLAYED_COLOR = (128, 128, 128)

def run_gui(board_size: int, num_players: int, 
            start_positions: set[tuple[int, int]],
             mode: Optional[str] = None) -> None:
    """Runs the GUI for the Blokus game.

    Args:
        board_size (int): The size of the board.
        num_players (int): The number of players in the game.
        start_positions (set[tuple[int, int]]): The starting 
        positions of the players.
        mode (str, optional): The game mode, which can be 'duo',
          'mono', or None.
    """
    pygame.init()
    pygame.font.init()
    font: pygame.font.Font = pygame.font.Font(None, 36)
    small_font: pygame.font.Font = pygame.font.Font(None, 24)

    width: int = (board_size + num_players*2) * CELL_SIZE
    if board_size < 12:
        height: int = 12 * CELL_SIZE
    else:
        height: int = board_size * CELL_SIZE
    screen: pygame.Surface = pygame.display.set_mode((width, height))
    pygame.display.set_caption('Blokus Game')

    game: Blokus = Blokus(num_players=num_players, size=board_size,
                           start_positions=start_positions)

    current_player: int = 1
    pending_piece_0, pending_piece = get_random_piece(game, current_player)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key in [pygame.K_LEFT, pygame.K_RIGHT,
                                    pygame.K_UP, pygame.K_DOWN]:
                    if pending_piece is not None:
                        pending_piece = move_pending_piece(
                            event.key, pending_piece, game)
                elif event.key == pygame.K_r:
                    if pending_piece is not None:
                        pending_piece.rotate_right()
                elif event.key == pygame.K_e:
                    if pending_piece is not None:
                        pending_piece.rotate_left()
                elif event.key == pygame.K_SPACE:
                    if pending_piece is not None:
                        pending_piece.flip_horizontally()
                elif event.key == pygame.K_q:
                    game.retire()
                    current_player = (current_player % num_players) + 1
                    while current_player in game.retired_players:
                        if game.game_over:
                            break
                        else:
                            current_player = (
                                current_player % num_players) + 1
                elif event.key == pygame.K_RETURN:
                    try:
                        if pending_piece is not None:
                            if game.maybe_place(pending_piece):
                                current_player = (
                                    current_player % num_players) + 1
                                pending_piece_0, pending_piece = (
                                    get_random_piece(game, current_player))
                                if pending_piece is None:
                                    running = False
                            else:
                                print("Failed to place piece")
                    except Exception as e:
                        print(f"Error: {e}")

                elif (event.unicode.upper() in string.ascii_uppercase
                       or event.unicode in '123457'): 
                    value = event.unicode.upper()
                    click.echo(f"Key pressed: {value}")
                    previous_piece = pending_piece
                    pending_piece_0, pending_piece = get_piece_by_value(
                        game, current_player, value)
                    if pending_piece_0 is None:
                        click.echo(f"Invalid shape value: {value}")
                        pending_piece = previous_piece


        screen.fill(BG_COLOR)
        draw_game_grid(screen, game.grid, start_positions)
        if pending_piece is not None:
            draw_pending_piece(screen, pending_piece)
            draw_bar(screen, game, small_font, pending_piece_0,
                      CELL_SIZE*board_size, 0)

        if game.game_over:
            winners = game.winners
            if winners is not None:
                winner_text = (
                    f"Game over! Player {' and '.join(map(str, winners))} won!")
                winner_surface = font.render(winner_text, True, LINE_COLOR)
                screen.blit(winner_surface, (
                    width // 2 - winner_surface.get_width() // 2,
                    20 + height // 2 - winner_surface.get_height() // 2))
        pygame.display.flip()
    pygame.quit()

def get_piece_by_value(game: Blokus, player: int, value: str
                       ) -> tuple[Optional[ShapeKind], Optional[Piece]]:
    """Selects a piece from the remaining pieces of a player based on
      input value.

    Args:
        game (Blokus): The game object containing game logic.
        player (int): The player.
        value (str): The value of the shape to select.

    Returns:
        tuple: A tuple containing the shape of the piece and the pending
          piece.
    """
    remaining_shapes = game.remaining_shapes(player)
    for shape_kind in remaining_shapes:
        if shape_kind.value == value:
            shape = game.shapes[shape_kind]
            piece = Piece(shape)
            mid_point = game.size // 2
            piece.set_anchor((mid_point, mid_point))
            return shape_kind, piece
    return None, None



def draw_game_grid(screen: pygame.Surface,
                    grid: list[list[Optional[tuple[int, ShapeKind]]]],
                    start_positions: set[tuple[int, int]]) -> None:
    """Draws the game grid with starting positions highlighted in green.

    Args:
        screen (pygame.Surface): The display screen for the grid
        grid (list[list[Optional[tuple[int, ShapeKind]]]]): The grid structure,
        where each cell contains a tuple of player number and shape kind,
          or None if empty.
        start_positions (set[tuple[int, int]]): A set of starting points.
    """
    board_size = len(grid)
    for x in range(board_size):
        for y in range(board_size):
            rect = pygame.Rect(y * CELL_SIZE, x * CELL_SIZE, CELL_SIZE,
                                CELL_SIZE)
            pygame.draw.rect(screen, LINE_COLOR, rect, 1)
            cell = grid[x][y]
            if cell:
                player, _ = cell
                pygame.draw.rect(screen, COLORS[player], rect)
            elif (x, y) in start_positions:
                pygame.draw.rect(screen, START_COLORS, rect)

def draw_pending_piece(screen: pygame.Surface, pending_piece: Piece
                       ) -> None:
    """Draws the pending piece on the grid

    Args:
        screen (pygame.Surface): The display screen for the grid
        pending_piece (Piece): The current piece waiting to place
         on the board.
    """
    shape = pending_piece.shape
    if pending_piece.anchor is not None:
        position = pending_piece.anchor
        base_x, base_y = position

        for dx, dy in shape.squares:
            x, y = base_x + dx, base_y + dy
            rect = pygame.Rect(y * CELL_SIZE, x * CELL_SIZE,
                                CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, PENDING_COLOR, rect)

def draw_bar(screen: pygame.Surface, game: Blokus, font: pygame.font.Font, 
             pending_piece: Optional[ShapeKind], start_x: int,
               start_y: int) -> None:
    """Draws a bar showing status of the pieces (played, pending, remaining)
    for each player, their status (retired or not), and their score.

    Args:
        screen (pygame.Surface): The display screen.
        game (Blokus): The game object containing game logic.
        font (pygame.font.Font): The font used for rendering text.
        pending_piece (Piece): The current piece waiting to place on the board.
        start_x (int): The x-coordinate for the start of the bar.
        start_y (int): The y-coordinate for the start of the bar.
    """
    line_height = 20
    column_width = 70  
    small_font = pygame.font.Font(None, 20)

    for player in range(1, game.num_players + 1):
        remaining_shapes = game.remaining_shapes(player)
        played_shapes = game.played_shapes(player)
        score = game.get_score(player)

        x = start_x + (player - 1) * column_width
        y = start_y

        player_text = f"Player {player}"
        player_color = COLORS[player] if player == game.curr_player else LINE_COLOR
        player_surface = small_font.render(player_text, True, player_color)
        screen.blit(player_surface, (x, y))
        y += line_height

        if player in game.retired_players:
            status = "Retired"
        else:
            status = "Active"
        status_surface = small_font.render(status, True, LINE_COLOR)
        screen.blit(status_surface, (x, y))
        y += line_height

        score_text = f"Score: {score}"
        score_surface = small_font.render(score_text, True, LINE_COLOR)
        screen.blit(score_surface, (x, y))
        y += line_height

        for shape in remaining_shapes:
            if shape == pending_piece:
                color = (PENDING_COLOR if player == game.curr_player
                          else COLORS[player])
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

def get_random_piece(game: Blokus, player: int
                     ) -> tuple[Optional[ShapeKind], Optional[Piece]]:
    """Generate pending piece for the player from their remaining shapes.

    Args:
        game (Blokus): The game object containing game logic.
        player (int): The player number that is in her/him turn.

    Returns:
        tuple[ShapeKind, Optional[Piece]]: A tuple containing the type of the
        shape and the piece object, or None if there are no available shapes.
    """
    available_shapes = game.remaining_shapes(player)
    if not available_shapes:
        print(f"No pieces to place for player {player}")
        return None, None
    shape_type = random.choice(list(available_shapes))
    shape = game.shapes[shape_type]
    mid_point = game.size // 2
    piece = Piece(shape)
    piece.set_anchor((mid_point, mid_point))
    return shape_type, piece

def move_pending_piece(key: int, piece: Piece, game: Blokus) -> Piece:
    """Moves the pending piece on the board based on keyboard input.

    Args:
        key (int): The pygame key code representing the arrow key pressed.
        piece (Piece): The piece currently pending.
        game (Blokus): The game object containing game logic.
        board_size (int): The size of the board.

    Returns:
        Piece: The updated piece after moving.
    """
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
        print("illegal move")
        piece.set_anchor((new_x-dx, new_y-dy))

    return piece

@click.command()
@click.option('-n', '--num-players', default=2,
               help='Number of players (default is 2)')
@click.option('-s', '--size', default=14,
               help='Board size (default is 14)')
@click.option('-p', '--start-position', type=(int, int), multiple=True,
               help='Start positions (multiple allowed)')
@click.option('--game', type=click.Choice(['mono', 'duo', 'classic-2',
                                           'classic-3', 'classic-4']),
                                             help='Game mode')
def main(num_players: int, size: int, start_position:
          Optional[set[tuple[int, int]]],
          game: Optional[str]) -> None:
    click.echo(f"num_players: {num_players}")
    click.echo(f"size: {size}")
    click.echo(f"start_position: {start_position}")
    click.echo(f"game: {game}")
    
    if game:
        if game == 'mini-1':
            click.echo("Running mini game")
            run_gui(board_size=5, num_players=1,
                     start_positions={(0, 0),(4, 4)}, mode=game)
        elif game == 'mini-2':
            click.echo("Running mini game")
            run_gui(board_size=5, num_players=2,
                     start_positions={(0, 0),(4, 4)}, mode=game)
        elif game == 'mono':
            click.echo("Running mono game")
            run_gui(board_size=11, num_players=1,
                     start_positions={(5, 5)}, mode=game)
        elif game == 'duo':
            click.echo("Running duo game")
            run_gui(board_size=14, num_players=2,
                     start_positions={(4, 4), (9, 9)}, mode=game)
        elif game == 'classic-2':
            click.echo("Running classic-2 game")
            run_gui(board_size=20, num_players=2,
                     start_positions={(0, 0),  (19, 0),  (0, 19), (19, 19)})
        elif game == 'classic-3':
            click.echo("Running classic-3 game")
            run_gui(board_size=20, num_players=3,
                     start_positions={(0, 0),  (19, 0),  (0, 19), (19, 19)})
        elif game == 'classic-4':
            click.echo("Running classic-4 game")
            run_gui(board_size=20, num_players=4,
                     start_positions={(0, 0),  (19, 0),  (0, 19), (19, 19)})
    else:
        if not start_position:
            start_position = {(4, 4), (9, 9)}
        else:
            start_position = set(start_position)
        
        click.echo(f"Final start_position: {start_position}")
        run_gui(board_size=size, num_players=num_players,
                 start_positions=start_position)

if __name__ == '__main__':
    main()
