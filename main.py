import os
import time
import random
class Game:

    player1board = []
    player2board = []
    player1attackBoard = []
    player2attackBoard = []
    turn = 0
    shipIndicator = "\033[44;97m \033[0m"
    hitIndicator = "\033[41m \033[0m"
    missIndicator = "\033[47;30m \033[0m"

    def __init__(self):
        self.state = "initialized"
        self.initBoard()

    def initBoard(self):
        self.player1board = [["_" for _ in range(10)] for _ in range(10)]
        self.player2board = [["_" for _ in range(10)] for _ in range(10)]
        self.player1attackBoard = [["_" for _ in range(10)] for _ in range(10)]
        self.player2attackBoard = [["_" for _ in range(10)] for _ in range(10)]

    def clear(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def printBoard(self):
        if self.turn % 2 == 0:
            board = self.player1board
        else:
            board = self.player2board
        self.clear()
        for row in range(10):
            letter = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"][row]
            for col in range(10):
                print(letter+str(col)+board[row][col], end=" ")
            print()
    
    def printCompleteBoard(self):
        self.clear()
        print("turn "+str(self.turn)+", player "+str(self.turn%2+1)+"'s turn")
        # top
        if self.turn % 2 == 0:
            board = self.player1attackBoard
        else:
            board = self.player2attackBoard
        for row in range(10):
            letter = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"][row]
            for col in range(10):
                print(letter+str(col)+board[row][col], end=" ")
            print()

        print("=======================================")

        # bottom
        if self.turn % 2 == 0:
            board = self.player1board
        else:
            board = self.player2board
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

    def userPlaceLoop(self, player, shipArray):
        # I realized later that there are 2 ships of size 3, maybe I'll fix it later
        if len(shipArray) == 0:
            self.turn+=1
            return
        
        self.printBoard()
        print(f"Player {player}, place your ship of size {shipArray[0]}.")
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
                self.userPlaceLoop(player, shipArray)
                return
            if abs(startCoords[1] - endCoords[1]) + 1 != shipArray[0]:
                self.waitPrint("Invalid ship size for the given coordinates.")
                self.userPlaceLoop(player, shipArray[0])
                return
            if startCoords[1] > endCoords[1]:
                startCoords[1], endCoords[1] = endCoords[1], startCoords[1]
            for col in range(startCoords[1], endCoords[1] + 1):
                if self.isShip(player, startCoords[0], col):
                    self.waitPrint("There is already a ship in that location.")
                    self.userPlaceLoop(player, shipArray[0])
                    return
        elif orientation == "v":
            if startCoords[1] != endCoords[1]:
                self.waitPrint("Invalid coordinates for vertical ship placement.")
                self.userPlaceLoop(player, shipArray[0])
                return
            if abs(startCoords[0] - endCoords[0]) + 1 != shipArray[0]:
                self.waitPrint("Invalid ship size for the given coordinates.")
                self.userPlaceLoop(player, shipArray[0])
                return
            if startCoords[0] > endCoords[0]:
                startCoords[0], endCoords[0] = endCoords[0], startCoords[0]
            for col in range(startCoords[1], endCoords[1] + 1):
                if self.isShip(player, startCoords[0], col):
                    self.waitPrint("There is already a ship in that location.")
                    self.userPlaceLoop(player, shipArray[0])
                    return
        else:
            self.waitPrint("Invalid orientation. Please enter H or V.")
            self.userPlaceLoop(player, shipArray[0])
            return

        # passed
        self.placeShip(player, shipArray[0], startCoords[0], startCoords[1], orientation)
        self.userPlaceLoop(player, shipArray[1:])

    def setBoard(self, player, board):
        if player == 1:
            self.player1board = board
        else:
            self.player2board = board
    
    def attack(self):
        self.printCompleteBoard()
        print(f"Player {self.turn%2+1}, It's your turn to attack.")
        attackCoords = input("Enter your attack coordinates (like A0): ").upper()
        attackCoords = list(attackCoords)
        attackCoords = [ord(attackCoords[0]) - 65, int(attackCoords[1])]

        if self.turn % 2 == 0:
            if self.isShip(2, attackCoords[0], attackCoords[1]):
                self.player1attackBoard[attackCoords[0]][attackCoords[1]] = self.hitIndicator
                self.player2board[attackCoords[0]][attackCoords[1]] = self.hitIndicator
                self.printCompleteBoard()
                self.waitPrint("Hit!", 1)
                self.turn += 1
            else:
                self.player1attackBoard[attackCoords[0]][attackCoords[1]] = self.missIndicator
                self.player2board[attackCoords[0]][attackCoords[1]] = self.missIndicator
                self.printCompleteBoard()
                self.waitPrint("Miss!", 1)
                self.turn += 1
        else:
            if self.isShip(1, attackCoords[0], attackCoords[1]):
                self.player2attackBoard[attackCoords[0]][attackCoords[1]] = self.hitIndicator
                self.player1board[attackCoords[0]][attackCoords[1]] = self.hitIndicator
                self.printCompleteBoard()
                self.waitPrint("Hit!", 1)
                self.turn += 1
            else:
                self.player2attackBoard[attackCoords[0]][attackCoords[1]] = self.missIndicator
                self.player1board[attackCoords[0]][attackCoords[1]] = self.missIndicator
                self.printCompleteBoard()
                self.waitPrint("Miss!", 1)
                self.turn += 1
    
    def botAttack(self, x, y, player):
        # attack with overrides, player is flipped
        attackCoords = [x, y]
        if player == 1:
            if self.isShip(2, attackCoords[0], attackCoords[1]):
                self.player1attackBoard[attackCoords[0]][attackCoords[1]] = self.hitIndicator
                self.player2board[attackCoords[0]][attackCoords[1]] = self.hitIndicator
                self.printCompleteBoard()
                # self.turn += 1
                return True
            else:
                self.player1attackBoard[attackCoords[0]][attackCoords[1]] = self.missIndicator
                self.player2board[attackCoords[0]][attackCoords[1]] = self.missIndicator
                self.printCompleteBoard()
                # self.turn += 1
                return False
        else:
            if self.isShip(1, attackCoords[0], attackCoords[1]):
                self.player2attackBoard[attackCoords[0]][attackCoords[1]] = self.hitIndicator
                self.player1board[attackCoords[0]][attackCoords[1]] = self.hitIndicator
                self.printCompleteBoard()
                # self.turn += 1
                return True
            else:
                self.player2attackBoard[attackCoords[0]][attackCoords[1]] = self.missIndicator
                self.player1board[attackCoords[0]][attackCoords[1]] = self.missIndicator
                self.printCompleteBoard()
                # self.turn += 1
                return False

    def isWin(self, player):
        if player == 1:
            board = self.player2board
        else:
            board = self.player1board

        for row in board:
            for cell in row:
                if cell == self.shipIndicator:
                    return False
        return True


class autoTester:
    shipIndicator = "\033[44;97m \033[0m"
    hitIndicator = "\033[41m \033[0m"
    missIndicator = "\033[47;30m \033[0m"

    def __init__(self, game):
        self.game = game
    
    # maybe replace with bot v bot testing using only 1 part of each in the future
    # def generateRandomBoard(self, shipArray):
    #     random.seed(time.time())
    #     board = [["_" for _ in range(10)] for _ in range(10)]
    #     # shipArray = [2, 3, 3, 4, 5]
    #     for ship_size in shipArray:
    #             orientation = random.choice(["h", "v"])
    #             if orientation == "h":
    #                 row = random.randint(0,9)
    #                 col = random.randint(0, 10-shipArray[0])
    #                 if all(board[row][c] == "_" for c in range(col, col+shipArray[0])):
    #                     for c in range(col, col+shipArray[0]):
    #                         board[row][c] = self.shipIndicator
    #                 else:
    #                     # retry
    #                     return self.generateRandomBoard(shipArray)
    #             else:
    #                 row = random.randint(0, 10-shipArray[0])
    #                 col = random.randint(0,9)
    #                 if all(board[r][col] == "_" for r in range(row, row+shipArray[0])):
    #                     for r in range(row, row+shipArray[0]):
    #                         board[r][col] = self.shipIndicator
    #                 else:
    #                     # retry
    #                     return self.generateRandomBoard(shipArray)
    #     return board

    def testOffensive(self, bot, visuals=True, delay=0.1, verbose=False, maxAttempts=1000): # player 1 is bot, player 2 is whatever
        for _ in range(maxAttempts):
            if self.game.isWin(1):
                break
            bot.attack(2) # attack player 2
            if visuals:
                self.game.printCompleteBoard()
                time.sleep(delay)

        data = bot.returnData()
        if verbose:
            print(f"Bot finished attacking in {data['attempts']} attempts, with {data['hits']}/17 hits and {data['misses']}/83 misses.")
            print(f"Accurecy: {data['hits']/data['attempts']*100:.2f}%")
        return data

    




# bots
class RandomBot:
    shipIndicator = "\033[44;97m \033[0m"
    hitIndicator = "\033[41m \033[0m"
    missIndicator = "\033[47;30m \033[0m"

    

    def __init__(self, game, player):
        self.game = game
        self.player = player

        self.board = [["_" for _ in range(10)] for _ in range(10)]
        self.attempts = 0
        self.misses = 0
        self.hits = 0

        self.attackMemory = [[0 for _ in range(10)] for _ in range(10)]
    
    def returnData(self):
        return {
            "attempts": self.attempts,
            "misses": self.misses,
            "hits": self.hits
        }
    
    def generateRandomBoard(self, shipArray):
        if len(shipArray) == 0:
            return self.board

        orientation = random.choice(["h", "v"])
        if orientation == "h":
            row = random.randint(0,9)
            col = random.randint(0, 10-shipArray[0])
            if all(self.board[row][c] == "_" for c in range(col, col+shipArray[0])):
                for c in range(col, col+shipArray[0]):
                    self.board[row][c] = self.shipIndicator
                return self.generateRandomBoard(shipArray[1:])
            else:
                # retry
                return self.generateRandomBoard(shipArray)
        else:
            row = random.randint(0, 10-shipArray[0])
            col = random.randint(0,9)
            if all(self.board[r][col] == "_" for r in range(row, row+shipArray[0])):
                for r in range(row, row+shipArray[0]):
                    self.board[r][col] = self.shipIndicator
                return self.generateRandomBoard(shipArray[1:])
            else:
                # retry
                return self.generateRandomBoard(shipArray)

    def setupBoard(self): # random ship placement to test defensive
        shipArray = [2, 3, 3, 4, 5]
        board = self.generateRandomBoard(shipArray)
        self.game.setBoard(self.player, board)

    def attack(self, player): # random attack to test offensive, attack x player
        attackCoords = [random.randint(0,9), random.randint(0,9)]
        if self.attackMemory[attackCoords[0]][attackCoords[1]] == 1:
            return self.attack(player) #retry
        self.attackMemory[attackCoords[0]][attackCoords[1]] = 1
        attackResult = self.game.botAttack(attackCoords[0], attackCoords[1], self.player)
        if attackResult:
            self.hits+=1
        else: 
            self.misses+=1
        self.attempts+=1
        


# Legacy code from before I decided to do automated testing
# Battleship = Game()
# Battleship.printBoard()
# # Battleship.userPlaceLoop(1, [2, 3, 3, 4, 5]) # start placing loop for player 1, ship size 2 (min)
# S = Battleship.shipIndicator
# Battleship.setBoard(1, [
#     [S  , S  , S  , S  , S  , "_", "_", "_", "_", "_"],
#     ["_", "_", "_", "_", "_", "_", "_", "_", "_", "_"],
#     ["_", S  , "_", "_", "_", "_", S  , S  , S  , S  ],
#     ["_", S  , "_", "_", "_", "_", "_", "_", "_", "_"],
#     ["_", S  , "_", "_", "_", "_", "_", "_", "_", "_"],
#     ["_", "_", "_", "_", S  , S  , S  , "_", "_", "_"],
#     ["_", "_", "_", "_", "_", "_", "_", "_", "_", "_"],
#     ["_", "_", "_", "_", "_", "_", "_", "_", S  , "_"],
#     ["_", "_", "_", "_", "_", "_", "_", "_", S  , "_"],
#     ["_", "_", "_", "_", "_", "_", "_", "_", "_", "_"]
# ])
# Battleship.printBoard()
# # Battleship.waitPrint("Player 1 has finished placing ships. Now it's Player 2's turn.", 3)

# # Battleship.printBoard(2)
# # Battleship.userPlaceLoop(2, [2, 3, 3, 4, 5]) # start placing loop for player 2, ship size 2 (min)
# # Battleship.printBoard(2)
# S = Battleship.shipIndicator
# Battleship.setBoard(2, [
#     [S  , S  , S  , S  , S  , "_", "_", "_", "_", "_"],
#     ["_", "_", "_", "_", "_", "_", "_", "_", "_", "_"],
#     ["_", S  , "_", "_", "_", "_", S  , S  , S  , S  ],
#     ["_", S  , "_", "_", "_", "_", "_", "_", "_", "_"],
#     ["_", S  , "_", "_", "_", "_", "_", "_", "_", "_"],
#     ["_", "_", "_", "_", "_", "_", "_", "_", "_", "_"],
#     ["_", "_", "_", "_", "_", "_", "_", "_", "_", "_"],
#     ["_", "_", "_", "_", "_", "_", "_", "_", S  , "_"],
#     ["_", "_", "_", "_", "_", "_", "_", "_", S  , "_"],
#     ["_", "_", "_", "_", "_", "_", "_", "_", "_", "_"]
# ])
# # Battleship.waitPrint("Player 2 has finished placing ships.", 3)

# # code only for user vs bot
# Battleship.attack()


Battleship = Game()
Tester = autoTester(Battleship)

#randomBot offensive testing
randomBot = RandomBot(Battleship, 1)
randomBot.setupBoard()
randomBot2 = RandomBot(Battleship, 2) # just for setup for player 2
randomBot2.setupBoard()
accuracyAvg = 0
attemptAvg = 0
runs = 10000
for _ in range(runs):
    # print(f"Test {_+1}/100")
    data = Tester.testOffensive(randomBot, visuals=True, delay=0.01, maxAttempts=1000)
    accuracyAvg += data['hits'] / data['attempts'] * 100
    attemptAvg += data['attempts']
print(f"Average accuracy: {accuracyAvg/runs:.2f}%")
print(f"Average attempts: {attemptAvg/runs:.2f}")