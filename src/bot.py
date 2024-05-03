import sys
from random import choice
from fakes import BlokusStub

def play_game(bot: BlokusStub):
    while not bot.game_over:
        moves = bot.available_moves()
        if not moves:
            bot.retire()
        move = choice(list(moves))
        bot.maybe_place(move)
    
def print_summary(bot_wins, ties, num_games):
    bot0_win_percent = bot_wins[0] / num_games * 100
    bot1_win_percent = bot_wins[1] / num_games * 100
    tie_percent = ties / num_games * 100

    print(f'Bot 0 Wins | {bot0_win_percent:.2f} %')
    print(f'Bot 1 Wins | {bot1_win_percent:.2f} %')
    print(f'Ties       | {tie_percent:.2f} %')

def main():
    num_games = int(sys.argv[1])
    bot_wins = [0, 0]
    ties = 0

    for _ in range(num_games):
        bot = BlokusStub(14, 2, {})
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
