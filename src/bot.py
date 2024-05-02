import sys
from random import choice
from fakes import BlokusStub

class BlokusBot(BlokusStub):
    def __init__(self, size=14, num_players=2, start_positions={(0, 0)}):
        super().__init__(size, num_players, start_positions)
        self.main()

    def play_game(self):
        while not self.game_over:
            moves = self.available_moves()
            if not moves:
                self.retire()
            move = choice(list(moves))
            print(self.curr_player)
            self.maybe_place(move)
    
    def print_summary(self, bot_wins, ties, num_games):
        bot0_win_percent = bot_wins[0] / num_games * 100
        bot1_win_percent = bot_wins[1] / num_games * 100
        tie_percent = ties / num_games * 100

        print(f'Bot 0 Wins | {bot0_win_percent:.2f} %')
        print(f'Bot 1 Wins | {bot1_win_percent:.2f} %')
        print(f'Ties       | {tie_percent:.2f} %')

    def main(self):
        num_games = int(sys.argv[1])
        bot_wins = [0, 0]
        ties = 0

        for _ in range(num_games):
            self.play_game()
            winner = self.winners
            if winner == [1]:
                bot_wins[0] += 1
            elif winner == [2]:
                bot_wins[1] += 1
            else:
                ties += 1

        self.print_summary(bot_wins, ties, num_games)

if __name__ == '__main__':
    BlokusBot()
