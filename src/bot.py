# Since we take flip and rotation into consideration,
# it will take a significant amount of time when running.
# Please be patient.

import sys
from random import choice
from blokus import Blokus
import click

def n_bot_play(bot: Blokus) -> None:
    moves = bot.available_moves()
    if not moves:
        bot.retire()
        return
    move = choice(list(moves))
    bot.maybe_place(move)

def s_bot_play(bot: Blokus) -> None:
    moves = bot.available_moves()
    if not moves:
        bot.retire()
        return
    maximum = 0
    for piece in moves:
        size = len(piece.squares())
        if size > maximum:
            maximum = size
            move = piece
    bot.maybe_place(move)

def u_bot_play(bot: Blokus) -> None:
    moves = bot.available_moves()
    if not moves:
        bot.retire()
        return
    minimum = 6
    for piece in moves:
        size = len(piece.squares())
        if size < minimum:
            minimum = size
            move = piece
    bot.maybe_place(move)

strategy_map = {
    'N': n_bot_play,
    'S': s_bot_play,
    'U': u_bot_play,
}

def play_game(bot: Blokus, player1_strategy, player2_strategy) -> None:
    while not bot.game_over:
        player1_strategy(bot)
        player2_strategy(bot)
    
def print_summary(bot_wins, ties, num_games, player1_type, player2_type):
    bot1_win_percent = bot_wins[0] / num_games * 100
    bot2_win_percent = bot_wins[1] / num_games * 100
    tie_percent = ties / num_games * 100

    print(f'Bot 1 ({player1_type}) Wins | {bot1_win_percent:.2f} %')
    print(f'Bot 2 ({player2_type}) Wins | {bot2_win_percent:.2f} %')
    print(f'Ties       | {tie_percent:.2f} %')

@click.command()
@click.option('-n', '--num-games', default=20)
@click.option('-1', '--player1', default='N', type=click.Choice(['S', 'N', 'U']))
@click.option('-2', '--player2', default='N', type=click.Choice(['S', 'N', 'U']))
def main(num_games, player1, player2):
    player1_strategy = strategy_map[player1]
    player2_strategy = strategy_map[player2]
    bot_wins = [0, 0]
    ties = 0

    for _ in range(num_games):
        bot = Blokus(2, 11, {(0, 0), (10, 10)})
        play_game(bot, player1_strategy, player2_strategy)
        winner = bot.winners
        if winner == [1]:
            bot_wins[0] += 1
        elif winner == [2]:
            bot_wins[1] += 1
        else:
            ties += 1

    print_summary(bot_wins, ties, num_games, player1, player2)

if __name__ == '__main__':
    main()
