class Game:
    turn = ""
    board = {
        'a1': None, 'b1': None, 'c1': None,
        'a2': None, 'b2': None, 'c2': None,
        'a3': None, 'b3': None, 'c3': None,
        }
    tally = {
        "X": 0,
        "O": 0,
    }
    def __init__(self, board, tally, turn ="X"or"O", tie=False, winner=None):
        self.turn = turn
        self.tie = tie
        self.winner = winner
        self.board = board
        self.tally = tally 
    
    def print_board(self):
        b = self.board
        print(f"""
                A   B   C
            1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
                ----------
            2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
                ----------
            3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)

    def print_message(self):
        ## If there is a tie: print("Tie game!")
        if (self.tie == True):
            print("Tie game!")
        ## If there is a winner: print(f"{self.winner} wins the game!")
        elif (self.winner == True):
            print(f"{self.winner} wins the game!")
        ## Otherwise: print(f"It's player {self.turn}'s turn!")
        else:
            print(f"It's player {self.turn}'s turn!")
    
    def check_for_winner(self):
        if (self.board['a1'] and (self.board['a1'] == self.board['b1'] == self.board['c1'])):
            self.winner = self.turn
            print(f"Congratulations {self.winner} is the Winner")
        elif (self.board['a2'] and (self.board['a2'] == self.board['b2'] == self.board['c2'])):
            self.winner = self.turn
            print(f"Congratulations {self.winner} is the Winner")
        elif (self.board['a3'] and (self.board['a3'] == self.board['b3'] == self.board['c3'])):
            self.winner = self.turn
            print(f"Congratulations {self.winner} is the Winner")
        elif (self.board['a1'] and (self.board['a1'] == self.board['a2'] == self.board['a3'])):
            self.winner = self.turn
            print(f"Congratulations {self.winner} is the Winner")
        elif (self.board['b1'] and (self.board['b1'] == self.board['b2'] == self.board['b3'])):
            self.winner = self.turn
            print(f"Congratulations {self.winner} is the Winner")
        elif (self.board['c1'] and (self.board['c1'] == self.board['c2'] == self.board['c3'])):
            self.winner = self.turn
            print(f"Congratulations {self.winner} is the Winner")
        elif (self.board['a1'] and (self.board['a1'] == self.board['b2'] == self.board['c3'])):
            self.winner = self.turn
            print(f"Congratulations {self.winner} is the Winner")
        elif (self.board['a3'] and (self.board['a3'] == self.board['b2'] == self.board['c1'])):
            self.winner = self.turn
            print(f"Congratulations {self.winner} is the Winner")
        else:
            return
        
    def check_for_tie(self): 
        if (all(val for val in self.board.values()) and self.winner == None):
            self.tie = True
            print("The Game is Tied!")
        else:
            return
            
    def switch_turn(self):
        if (self.turn == "X"):
            self.turn = "O"
        elif (self.turn == "O"):
            self.turn = "X"
        else: 
            return

    def get_move(self):
        while (self.winner == None and self.tie == False):
            move = input(f"Enter a valid move (example: A1): ").lower()
            if (move not in self.board or self.board[move] != None):    
                print(f"Invalid Input: {move}")
            for key, val in self.board.items():
                if (move == key and val == None):
                    self.board[key] = self.turn
                    self.print_board()
                    self.check_for_winner()
                    self.check_for_tie()
                    self.switch_turn()
                elif (self.winner != None or self.tie == True):
                    self.tally[self.winner] += 1
                    print(f"Tally: X = {self.tally["X"]} | O = {self.tally["O"]}")
                    play_again = input("Would you like to play again?(Y/N)")
                    if (play_again.lower() == "y"):
                        self.winner = None
                        self.tie = False
                        self.turn = "X"
                        self.board = {
                        'a1': None, 'b1': None, 'c1': None,
                        'a2': None, 'b2': None, 'c2': None,
                        'a3': None, 'b3': None, 'c3': None,
                        }
                        print(f"\n\n\nWelcome to your New Game!")
                        self.print_board()
                        
                    elif (play_again.lower() == "n"):
                        return
                    
        
            
    def render(self):
        # Call upon print_board
        self.print_board()
        ## Call upon print_message
        self.print_message()
        self.get_move()
        # self.check_for_winner()

    def play_game(self):
        print(f"Hello welcome to Tic-Tac-Toe it's {self.turn}'s turn!")
        self.render()
        
game_1 = Game(Game.board, Game.tally)
game_1.play_game()

