import sys
from random import choice
from fakes import BlokusFake

def bot1_play(bot: BlokusFake):
    moves = bot.available_moves()
    if not moves:
        bot.retire()
        return
    move = choice(list(moves))
    bot.maybe_place(move)

def bot2_play(bot: BlokusFake):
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

def play_game(bot: BlokusFake):
    while not bot.game_over:
        bot1_play(bot)
        bot2_play(bot)
    
def print_summary(bot_wins, ties, num_games):
    bot1_win_percent = bot_wins[0] / num_games * 100
    bot2_win_percent = bot_wins[1] / num_games * 100
    tie_percent = ties / num_games * 100

    print(f'Bot 1 Wins | {bot1_win_percent:.2f} %')
    print(f'Bot 2 Wins | {bot2_win_percent:.2f} %')
    print(f'Ties       | {tie_percent:.2f} %')

def main():
    num_games = int(sys.argv[1])
    bot_wins = [0, 0]
    ties = 0

    for _ in range(num_games):
        bot = BlokusFake(2, 11, {(0, 0), (10, 10)})
        play_game(bot)
        winner = bot.winners
        if winner == [1]:
            bot_wins[0] += 1
        elif winner == [2]:
            bot_wins[1] += 1
        else:
            ties += 1

    print_summary(bot_wins, ties, num_games)

if __name__ == '__main__':
    main()
