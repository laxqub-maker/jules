import random

# Constants
PLAYERS = ['RED', 'GREEN', 'YELLOW', 'BLUE']
STARTING_AREA = -1
HOME = 999
BOARD_SIZE = 52
HOME_COLUMN_SIZE = 6

START_POSITIONS = {'RED': 0, 'GREEN': 13, 'YELLOW': 26, 'BLUE': 39}
HOME_COLUMN_START = {'RED': 100, 'GREEN': 200, 'YELLOW': 300, 'BLUE': 400}
HOME_ENTRY = {'RED': 50, 'GREEN': 11, 'YELLOW': 24, 'BLUE': 37}
SAFE_SPOTS = [0, 8, 13, 21, 26, 34, 39, 47]

class LudoGame:
    def __init__(self):
        self.players = PLAYERS
        self.current_player_index = 0
        self.pawns = {player: [STARTING_AREA] * 4 for player in self.players}
        self.die_roll = 0
        self.winner = None

    def print_welcome_message(self):
        print("Welcome to Ludo: A Game of Strategy and Chance!")
        print("\n[Setup Instructions]")
        print("1. Gather your players and choose a game board.")
        print("2. Each player selects a color and places their four pawns in the corresponding starting area.")
        print("3. Decide who goes first by rolling the dice. The highest roller starts!")
        print("\n[Gameplay Overview]")
        print("Ludo is played in turns. Each player rolls a die and moves their pawns according to the die’s value. The goal is to move all your pawns to the home area before your opponents do!")

    def set_pawns(self, pawns_state):
        self.pawns = pawns_state

    def display_board(self):
        print("\n--- Current Board State ---")
        for player in self.players:
            pawn_positions = []
            for pos in self.pawns[player]:
                if pos == STARTING_AREA: pawn_positions.append("Start")
                elif pos == HOME: pawn_positions.append("Home")
                else: pawn_positions.append(str(pos))
            print(f"{player}: {', '.join(pawn_positions)}")
        print("---------------------------\n")

    def roll_die(self, forced_roll=None):
        if forced_roll: self.die_roll = forced_roll
        else: self.die_roll = random.randint(1, 6)
        print(f"You rolled a {self.die_roll}!")
        return self.die_roll

    def get_new_position(self, player, pawn_index, die_roll):
        current_pos = self.pawns[player][pawn_index]
        if current_pos == STARTING_AREA:
            return START_POSITIONS[player] if die_roll == 6 else -1
        if current_pos >= HOME_COLUMN_START[player]:
            return current_pos + die_roll
        entry_pos = HOME_ENTRY[player]
        i = 1
        pos = current_pos
        while i <= die_roll:
            if pos == entry_pos:
                remaining_roll = die_roll - i
                if remaining_roll < HOME_COLUMN_SIZE:
                    return HOME_COLUMN_START[player] + remaining_roll
                else: return -1
            pos = (pos + 1) % BOARD_SIZE
            i += 1
        return (current_pos + die_roll) % BOARD_SIZE

    def is_move_valid(self, player, pawn_index, die_roll):
        pos = self.pawns[player][pawn_index]
        if pos == HOME: return False
        if pos == STARTING_AREA and die_roll != 6: return False
        new_pos = self.get_new_position(player, pawn_index, die_roll)
        if new_pos == -1: return False
        if new_pos in self.pawns[player]: return False
        if new_pos >= HOME_COLUMN_START[player] + HOME_COLUMN_SIZE: return False
        return True

    def get_possible_moves(self, player, die_roll):
        possible_moves = []
        for i, pos in enumerate(self.pawns[player]):
            if self.is_move_valid(player, i, die_roll):
                possible_moves.append(i)
        return possible_moves

    def move_pawn(self, player, pawn_index, die_roll):
        old_pos = self.pawns[player][pawn_index]
        new_pos = self.get_new_position(player, pawn_index, die_roll)
        self.pawns[player][pawn_index] = new_pos
        print(f"Moved pawn {pawn_index} to position {new_pos}.")

        if new_pos >= HOME_COLUMN_START[player] and old_pos < HOME_COLUMN_START[player]:
            print("“You’re on the home stretch! Move your pawn toward the home area.”")

        if new_pos in SAFE_SPOTS:
            print("“You’ve found a safe haven! Your pawn is safe here.”")

        if new_pos == HOME_COLUMN_START[player] + HOME_COLUMN_SIZE - 1:
            self.pawns[player][pawn_index] = HOME
            print("A pawn has reached home!")

        if new_pos < 100 and new_pos not in SAFE_SPOTS:
            for opponent in self.players:
                if opponent != player:
                    for i, opp_pawn_pos in enumerate(self.pawns[opponent]):
                        if opp_pawn_pos == new_pos:
                            self.pawns[opponent][i] = STARTING_AREA
                            print(f"“You’ve outsmarted your opponent! Their pawn is sent back to the start.”")

        if all(p == HOME for p in self.pawns[player]):
            self.winner = player

def main():
    game = LudoGame()
    game.print_welcome_message()

    while not game.winner:
        game.display_board()
        current_player = game.players[game.current_player_index]
        print(f"\n--- {current_player}'s Turn ---")

        input("Press Enter to roll the die...")
        die_roll = game.roll_die()

        possible_moves = game.get_possible_moves(current_player, die_roll)

        if not possible_moves:
            print("No possible moves. Skipping turn.")
        elif len(possible_moves) == 1:
            game.move_pawn(current_player, possible_moves[0], die_roll)
        else:
            while True:
                print("You have multiple possible moves:")
                for pawn_index in possible_moves:
                    print(f"  - Pawn {pawn_index} (at position {game.pawns[current_player][pawn_index]})")

                try:
                    choice = int(input("Which pawn would you like to move? "))
                    if choice in possible_moves:
                        game.move_pawn(current_player, choice, die_roll)
                        break
                    else:
                        print("Invalid choice. Please pick a valid pawn index.")
                except ValueError:
                    print("Invalid input. Please enter a number.")

        if game.winner:
            print(f"\n“Congratulations! {game.winner} has successfully guided all their pawns home and emerged victorious!”")
            break

        if die_roll != 6:
            game.current_player_index = (game.current_player_index + 1) % len(game.players)
        else:
            print("“A lucky roll! Move a pawn out of the starting area and take another turn!”")

    print("\nThank you for playing Ludo! May your dice rolls be ever in your favor!")

if __name__ == "__main__":
    main()
