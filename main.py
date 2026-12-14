import os
import time
class Game:

    player1board = []
    player2board = []
    player1attackBoard = []
    player2attackBoard = []
    turn = 0
    shipIndicator = "\033[44;97m \033[0m"

    def __init__(self):
        self.state = "initialized"
        self.initBoard()

    def initBoard(self):
        self.player1board = [["_" for _ in range(10)] for _ in range(10)]
        self.player2board = [["_" for _ in range(10)] for _ in range(10)]

    def clear(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def printBoard(self, turn):
        if turn == 1:
            board = self.player1board
        else:
            board = self.player2board
        self.clear()
        for row in range(10):
            letter = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"][row]
            for col in range(10):
                print(letter+str(col)+board[row][col], end=" ")
            print()
    
    def printCompleteBoard(self, turn):
        # top
        if turn % 2 == 0:
            board = self.player1attackBoard
        else:
            board = self.player2attackBoard
        self.clear()
        for row in range(10):
            letter = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"][row]
            for col in range(10):
                print(letter+str(col)+board[row][col], end=" ")
            print()

        print("================================")

        # bottom
        if turn % 2 == 0:
            board = self.player1board
        else:
            board = self.player2board
        self.clear()
        for row in range(10):
            letter = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"][row]
            for col in range(10):
                print(letter+str(col)+board[row][col], end=" ")
            print()

    def placeShip(self, player, ship_size, start_row, start_col, orientation):
        if player == 1:
            board = self.player1board
        else:
            board = self.player2board

        if orientation == "h":
            for col in range(start_col, start_col + ship_size):
                board[start_row][col] = self.shipIndicator
        elif orientation == "v":
            for row in range(start_row, start_row + ship_size):
                board[row][start_col] = self.shipIndicator

    def isShip(self, player, row, col):
        if player == 1:
            board = self.player1board
        else:
            board = self.player2board

        return board[row][col] == self.shipIndicator

    def waitPrint(self, message, delay=2):
        print(message)
        time.sleep(delay)

    def userPlaceLoop(self, player, currentship):
        if currentship > 5:
            return
        
        self.printBoard(player)
        print(f"Player {player}, place your ship of size {currentship}.")
        orientation = input("Enter orientation (H/V): ").lower()

        startCoords = input("Enter your starting coordinates (like A0): ").upper()
        startCoords = list(startCoords)
        startCoords = [ord(startCoords[0]) - 65, int(startCoords[1])]

        endCoords = input("Enter your ending coordinates (like A0): ").upper()
        endCoords = list(endCoords)
        endCoords = [ord(endCoords[0]) - 65, int(endCoords[1])]

        # is valid
        if orientation == "h":
            if startCoords[0] != endCoords[0]:
                self.waitPrint("Invalid coordinates for horizontal ship placement.")
                self.userPlaceLoop(player, currentship)
                return
            if abs(startCoords[1] - endCoords[1]) + 1 != currentship:
                self.waitPrint("Invalid ship size for the given coordinates.")
                self.userPlaceLoop(player, currentship)
                return
            if startCoords[1] > endCoords[1]:
                startCoords[1], endCoords[1] = endCoords[1], startCoords[1]
            for col in range(startCoords[1], endCoords[1] + 1):
                if self.isShip(player, startCoords[0], col):
                    self.waitPrint("There is already a ship in that location.")
                    self.userPlaceLoop(player, currentship)
                    return
        elif orientation == "v":
            if startCoords[1] != endCoords[1]:
                self.waitPrint("Invalid coordinates for vertical ship placement.")
                self.userPlaceLoop(player, currentship)
                return
            if abs(startCoords[0] - endCoords[0]) + 1 != currentship:
                self.waitPrint("Invalid ship size for the given coordinates.")
                self.userPlaceLoop(player, currentship)
                return
            if startCoords[0] > endCoords[0]:
                startCoords[0], endCoords[0] = endCoords[0], startCoords[0]
            for col in range(startCoords[1], endCoords[1] + 1):
                if self.isShip(player, startCoords[0], col):
                    self.waitPrint("There is already a ship in that location.")
                    self.userPlaceLoop(player, currentship)
                    return
        else:
            self.waitPrint("Invalid orientation. Please enter H or V.")
            self.userPlaceLoop(player, currentship)
            return

        self.placeShip(player, currentship, startCoords[0], startCoords[1], orientation)
        self.userPlaceLoop(player, currentship + 1)

    def setBoard(self, player, board):
        if player == 1:
            self.player1board = board
        else:
            self.player2board = board
            


Battleship = Game()
Battleship.printBoard(1)
Battleship.userPlaceLoop(1, 2) # start placing loop for player 1, ship size 2 (min)
Battleship.printBoard(1)
Battleship.waitPrint("Player 1 has finished placing ships. Now it's Player 2's turn.", 5)
# Battleship.printBoard(2)
# Battleship.userPlaceLoop(2, 2) # start placing loop for player 2, ship size 2 (min)
# Battleship.printBoard(2)
S = Battleship.shipIndicator
Battleship.setBoard(2, [
    [S  , S  , S  , S  , S  , "_", "_", "_", "_", "_"],
    ["_", "_", "_", "_", "_", "_", "_", "_", "_", "_"],
    ["_", S  , "_", "_", "_", "_", S  , S  , S  , S  ],
    ["_", S  , "_", "_", "_", "_", "_", "_", "_", "_"],
    ["_", S  , "_", "_", "_", "_", "_", "_", "_", "_"],
    ["_", "_", "_", "_", S  , S  , S  , "_", "_", "_"],
    ["_", "_", "_", "_", "_", "_", "_", "_", "_", "_"],
    ["_", "_", "_", "_", "_", "_", "_", "_", S  , "_"],
    ["_", "_", "_", "_", "_", "_", "_", "_", S  , "_"],
    ["_", "_", "_", "_", "_", "_", "_", "_", "_", "_"]
])
