import os
import time
import random
class Game:  
    shipIndicator = "\033[44;97m \033[0m"
    hitIndicator = "\033[41m \033[0m"
    missIndicator = "\033[47;30m \033[0m"

    def __init__(self):
        self.initBoard()
        self.player1board = []
        self.player2board = []
        self.player1attackBoard = []
        self.player2attackBoard = []
        self.turn = 0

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
    
    def botAttack(self, x, y, player, visuals=False):
        # attack with overrides, player is flipped
        attackCoords = [x, y]
        if player == 1:
            if self.isShip(2, attackCoords[0], attackCoords[1]):
                self.player1attackBoard[attackCoords[0]][attackCoords[1]] = self.hitIndicator
                self.player2board[attackCoords[0]][attackCoords[1]] = self.hitIndicator
                if visuals:
                    self.printCompleteBoard()
                # self.turn += 1
                return True
            else:
                self.player1attackBoard[attackCoords[0]][attackCoords[1]] = self.missIndicator
                self.player2board[attackCoords[0]][attackCoords[1]] = self.missIndicator
                if visuals:
                    self.printCompleteBoard()
                # self.turn += 1
                return False
        else:
            if self.isShip(1, attackCoords[0], attackCoords[1]):
                self.player2attackBoard[attackCoords[0]][attackCoords[1]] = self.hitIndicator
                self.player1board[attackCoords[0]][attackCoords[1]] = self.hitIndicator
                if visuals:
                    self.printCompleteBoard()
                # self.turn += 1
                return True
            else:
                self.player2attackBoard[attackCoords[0]][attackCoords[1]] = self.missIndicator
                self.player1board[attackCoords[0]][attackCoords[1]] = self.missIndicator
                if visuals:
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

    def reset(self):
        self.initBoard()
        self.turn = 0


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

    def testOffensive(self, bot, visuals=True, delay=0.1, verbose=False, userStep=False, botDebug=False, maxAttempts=1000): # player 1 is bot, player 2 is whatever
        for _ in range(maxAttempts):
            if self.game.isWin(1):
                break
            bot.attack(2, visuals=visuals) # attack player 2
            # if visuals:
                # self.game.printCompleteBoard()
            time.sleep(delay)
            if botDebug:
                bot.printDebug()
            if userStep:
                input("Press Enter to continue...")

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
        success = False
        while not success:
            if orientation == "h":
                row = random.randint(0,9)
                col = random.randint(0, 10-shipArray[0])
                if all(self.board[row][c] == "_" for c in range(col, col+shipArray[0])):
                    for c in range(col, col+shipArray[0]):
                        self.board[row][c] = self.shipIndicator
                    success = True
                    return self.generateRandomBoard(shipArray[1:])
                else:
                    # retry
                   continue
            else:
                row = random.randint(0, 10-shipArray[0])
                col = random.randint(0,9)
                if all(self.board[r][col] == "_" for r in range(row, row+shipArray[0])):
                    for r in range(row, row+shipArray[0]):
                        self.board[r][col] = self.shipIndicator
                    success = True
                    return self.generateRandomBoard(shipArray[1:])
                else:
                    # retry
                    continue

    def setupBoard(self): # random ship placement to test defensive
        shipArray = [2, 3, 3, 4, 5]
        board = self.generateRandomBoard(shipArray)
        self.game.setBoard(self.player, board)

    def attack(self, player, visuals=False): # random attack to test offensive, attack x player
        success = False
        while not success:
            attackCoords = [random.randint(0,9), random.randint(0,9)]
            if self.attackMemory[attackCoords[0]][attackCoords[1]] == 1:
                continue
            self.attackMemory[attackCoords[0]][attackCoords[1]] = 1
            attackResult = self.game.botAttack(attackCoords[0], attackCoords[1], self.player, visuals=visuals)
            if attackResult:
                self.hits+=1
            else: 
                self.misses+=1
            self.attempts+=1
            success = True
    def printDebug(self):
        print(f"Attack Memory: {self.attackMemory}")

    def reset(self):
        self.board = [["_" for _ in range(10)] for _ in range(10)]
        self.attempts = 0
        self.misses = 0
        self.hits = 0

        self.attackMemory = [[0 for _ in range(10)] for _ in range(10)]

class SmartRandomBot:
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
        self.searchQueue = []
        self.isSearchMode = False
        self.isAttackMode = False
        self.origin = None
        self.direction = []
        self.attackStep = 2
    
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

    def attack(self, player, visuals=False): # random attack to test offensive, attack x player
        # random attack until detection, does a cross test, then goes in detected directions
        attackCoords = None
        if self.isAttackMode and len(self.direction) > 0: # attack down a ship
            if self.direction[0] == "up":
                attackCoords = [self.origin[0]-self.attackStep, self.origin[1]]
            elif self.direction[0] == "down":
                attackCoords = [self.origin[0]+self.attackStep, self.origin[1]]
            elif self.direction[0] == "left":
                attackCoords = [self.origin[0], self.origin[1]-self.attackStep]
            elif self.direction[0] == "right":
                attackCoords = [self.origin[0], self.origin[1]+self.attackStep]
            if not((0 <= attackCoords[0] <= 9 and 0 <= attackCoords[1] <=9)) or self.attackMemory[attackCoords[0]][attackCoords[1]] == 1:
                self.finishedDirection()
                return self.attack(player, visuals=visuals) #retry                
        elif self.isSearchMode: # searching for ship directions
            attackCoords = self.searchQueue.pop(0)
            if self.attackMemory[attackCoords[0]][attackCoords[1]] == 1:
                return self.attack(player, visuals=visuals) #retry
        else: # randomly looking for a new bite
            attackCoords = [random.randint(0,9), random.randint(0,9)]
            if self.attackMemory[attackCoords[0]][attackCoords[1]] == 1:
                return self.attack(player, visuals=visuals) #retry
        
        self.attackMemory[attackCoords[0]][attackCoords[1]] = 1
        attackResult = self.game.botAttack(attackCoords[0], attackCoords[1], self.player, visuals=visuals)
        
        if attackResult:
            if self.isSearchMode:
                if self.origin[0] > attackCoords[0] and attackCoords[0] > 0:
                    self.direction.append("up")
                elif self.origin[0] < attackCoords[0] and attackCoords[0] < 9:
                    self.direction.append("down")
                elif attackCoords[1] > self.origin[1] and attackCoords[1] > 0:
                    self.direction.append("right")
                elif attackCoords[1] < self.origin[1] and attackCoords[1] < 9:
                    self.direction.append("left")
            elif self.isAttackMode:
                self.attackStep+=1
            else: 
                self.isSearchMode = True
                self.findDirection(attackCoords[0], attackCoords[1])
                self.origin = attackCoords
        else:
            self.finishedDirection()
                
                
        if len(self.searchQueue) == 0 and self.isSearchMode:
            self.isSearchMode = False
            self.isAttackMode = True


        
        if attackResult:
            self.hits+=1
        else: 
            self.misses+=1
        self.attempts+=1

    def findDirection(self, x, y):
        # left top right bottom
        if x > 0 and self.attackMemory[x-1][y] == 0:
            self.searchQueue.append([x-1, y])
        if y > 0 and self.attackMemory[x][y-1] == 0:
            self.searchQueue.append([x, y-1])
        if x < 9 and self.attackMemory[x+1][y] == 0:
            self.searchQueue.append([x+1, y])
        if y < 9 and self.attackMemory[x][y+1] == 0:
            self.searchQueue.append([x, y+1])

    def finishedDirection(self):
         if self.isAttackMode:
            if len(self.direction) > 0:
                self.direction.pop(0)
            if len(self.direction) == 0:
                self.isAttackMode = False
            self.attackStep = 2

    def printDebug(self):
        print(f"Search Mode: {self.isSearchMode}, Attack Mode: {self.isAttackMode}, Origin: {self.origin}, Direction: {self.direction}, Search Queue: {self.searchQueue}")

    def reset(self):
        self.board = [["_" for _ in range(10)] for _ in range(10)]
        self.attempts = 0
        self.misses = 0
        self.hits = 0

        self.attackMemory = [[0 for _ in range(10)] for _ in range(10)]
        self.searchQueue = []
        self.isSearchMode = False
        self.isAttackMode = False
        self.origin = None
        self.direction = []
        self.attackStep = 2

class GridHunterBot:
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
        self.searchQueue = []
        self.isSearchMode = False
        self.isAttackMode = False
        self.origin = None
        self.direction = []
        self.attackStep = 2
        self.gridPos = [0,1] # y,x
    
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

    def attack(self, player, visuals=False): # random attack to test offensive, attack x player
        # random attack until detection, does a cross test, then goes in detected directions
        attackCoords = None
        success = False
        while not success:
            if self.isAttackMode: # attack down a ship
                if self.direction[0] == "up":
                    attackCoords = [self.origin[0]-self.attackStep, self.origin[1]]
                elif self.direction[0] == "down":
                    attackCoords = [self.origin[0]+self.attackStep, self.origin[1]]
                elif self.direction[0] == "left":
                    attackCoords = [self.origin[0], self.origin[1]-self.attackStep]
                elif self.direction[0] == "right":
                    attackCoords = [self.origin[0], self.origin[1]+self.attackStep]
                if not((0 <= attackCoords[0] <= 9 and 0 <= attackCoords[1] <=9)) or self.attackMemory[attackCoords[0]][attackCoords[1]] == 1:
                    self.finishedDirection()
                    continue               
            elif self.isSearchMode: # searching for ship directions
                if len(self.searchQueue) == 0:
                    self.isSearchMode = False
                    if len(self.direction) != 0:
                        self.isAttackMode = True
                    continue
                attackCoords = self.searchQueue.pop(0)
                if self.attackMemory[attackCoords[0]][attackCoords[1]] == 1:
                    continue
            else: # randomly looking for a new bite
                attackCoords = self.gridPos
                if self.attackMemory[attackCoords[0]][attackCoords[1]] == 1:
                    self.advanceGrid()
                    continue
            success = True
        
        self.attackMemory[attackCoords[0]][attackCoords[1]] = 1
        attackResult = self.game.botAttack(attackCoords[0], attackCoords[1], self.player, visuals=visuals)
        
        if attackResult:
            if self.isSearchMode:
                if self.origin[0] > attackCoords[0] and attackCoords[0] > 0:
                    self.direction.append("up")
                elif self.origin[0] < attackCoords[0] and attackCoords[0] < 9:
                    self.direction.append("down")
                elif attackCoords[1] > self.origin[1] and attackCoords[1] > 0:
                    self.direction.append("left")
                elif attackCoords[1] < self.origin[1] and attackCoords[1] < 9:
                    self.direction.append("right")
            elif self.isAttackMode:
                self.attackStep+=1
            else: 
                self.isSearchMode = True
                self.findDirection(attackCoords[0], attackCoords[1])
                self.origin = attackCoords
        else:
            self.finishedDirection()
                
                
        if len(self.searchQueue) == 0 and self.isSearchMode and len(self.direction) != 0:
            self.isSearchMode = False
            self.isAttackMode = True


        
        if attackResult:
            self.hits+=1
        else: 
            self.misses+=1
        self.attempts+=1

    def findDirection(self, x, y):
        # left top right bottom
        if x > 0 and self.attackMemory[x-1][y] == 0:
            self.searchQueue.append([x-1, y])
        if y > 0 and self.attackMemory[x][y-1] == 0:
            self.searchQueue.append([x, y-1])
        if x < 9 and self.attackMemory[x+1][y] == 0:
            self.searchQueue.append([x+1, y])
        if y < 9 and self.attackMemory[x][y+1] == 0:
            self.searchQueue.append([x, y+1])

    def finishedDirection(self):
         if self.isAttackMode:
            self.direction.pop(0)
            if len(self.direction) == 0:
                self.isAttackMode = False
            self.attackStep = 2

    def advanceGrid(self):
        # y,x
        if self.gridPos[1] < 8:
            self.gridPos[1] += 2
        else:
            currentRowType = self.gridPos[1] %  2
            self.gridPos[0] += 1
            if self.gridPos[0] > 9:
                self.gridPos = [0,0]
            else:
                self.gridPos[1] = 0 if currentRowType == 1 else 1

    def printDebug(self):
        print(f"Search Mode: {self.isSearchMode}, Attack Mode: {self.isAttackMode}, Origin: {self.origin}, Direction: {self.direction}, Search Queue: {self.searchQueue}, Grid Position: {self.gridPos}")

    def reset(self):
        self.board = [["_" for _ in range(10)] for _ in range(10)]
        self.attempts = 0
        self.misses = 0
        self.hits = 0

        self.attackMemory = [[0 for _ in range(10)] for _ in range(10)]
        self.searchQueue = []
        self.isSearchMode = False
        self.isAttackMode = False
        self.origin = None
        self.direction = []
        self.attackStep = 2
        self.gridPos = [0,1] # y,x

class Bram8Bot:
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
        self.searchQueue = []
        self.isSearchMode = False
        self.isAttackMode = False
        self.origin = None
        self.direction = []
        self.stage1attackStep = 4
        self.stage2attackStep = 2
        self.gridPos = [0,3] # y,x
        self.distanceFromEnd = 2
    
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

    def attack(self, player, visuals=False): # random attack to test offensive, attack x player
        # random attack until detection, does a cross test, then goes in detected directions
        attackCoords = None
        success = False
        while not success:
            if self.isAttackMode: # attack down a ship
                if self.direction[0] == "up":
                    attackCoords = [self.origin[0]-self.stage2attackStep, self.origin[1]]
                elif self.direction[0] == "down":
                    attackCoords = [self.origin[0]+self.stage2attackStep, self.origin[1]]
                elif self.direction[0] == "left":
                    attackCoords = [self.origin[0], self.origin[1]-self.stage2attackStep]
                elif self.direction[0] == "right":
                    attackCoords = [self.origin[0], self.origin[1]+self.stage2attackStep]
                if not((0 <= attackCoords[0] <= 9 and 0 <= attackCoords[1] <=9)) or self.attackMemory[attackCoords[0]][attackCoords[1]] == 1:
                    self.finishedDirection()
                    continue               
            elif self.isSearchMode: # searching for ship directions
                if len(self.searchQueue) == 0:
                    self.isSearchMode = False
                    if len(self.direction) != 0:
                        self.isAttackMode = True
                    continue
                attackCoords = self.searchQueue.pop(0)
                if self.attackMemory[attackCoords[0]][attackCoords[1]] == 1:
                    continue
            else: # randomly looking for a new bite
                attackCoords = self.gridPos
                if self.attackMemory[attackCoords[0]][attackCoords[1]] == 1:
                    self.advanceGrid()
                    continue
            success = True
        
        self.attackMemory[attackCoords[0]][attackCoords[1]] = 1
        attackResult = self.game.botAttack(attackCoords[0], attackCoords[1], self.player, visuals=visuals)
        
        if attackResult:
            if self.isSearchMode:
                if self.origin[0] > attackCoords[0] and attackCoords[0] > 0:
                    self.direction.append("up")
                elif self.origin[0] < attackCoords[0] and attackCoords[0] < 9:
                    self.direction.append("down")
                elif attackCoords[1] > self.origin[1] and attackCoords[1] > 0:
                    self.direction.append("left")
                elif attackCoords[1] < self.origin[1] and attackCoords[1] < 9:
                    self.direction.append("right")
            elif self.isAttackMode:
                self.stage2attackStep+=1
            else: 
                self.isSearchMode = True
                self.findDirection(attackCoords[0], attackCoords[1])
                self.origin = attackCoords
                self.stage2attackStep = 2
        else:
            if self.isAttackMode:
                self.finishedDirection()
                
                
        if len(self.searchQueue) == 0 and self.isSearchMode and len(self.direction) != 0:
            self.isSearchMode = False
            self.isAttackMode = True


        
        if attackResult:
            self.hits+=1
        else: 
            self.misses+=1
        self.attempts+=1

    def findDirection(self, x, y):
        # left top right bottom
        if x > 0 and self.attackMemory[x-1][y] == 0:
            self.searchQueue.append([x-1, y])
        if y > 0 and self.attackMemory[x][y-1] == 0:
            self.searchQueue.append([x, y-1])
        if x < 9 and self.attackMemory[x+1][y] == 0:
            self.searchQueue.append([x+1, y])
        if y < 9 and self.attackMemory[x][y+1] == 0:
            self.searchQueue.append([x, y+1])

    def finishedDirection(self):
         if self.isAttackMode:
            self.direction.pop(0)
            self.stage2attackStep = 2
            if len(self.direction) == 0:
                self.isAttackMode = False

    def advanceGrid(self):
        # y,x
        if self.gridPos[1] < 9-self.distanceFromEnd:
            self.gridPos[1] += self.stage1attackStep
            return
        if self.gridPos[1] < 9+self.distanceFromEnd > 9 and self.gridPos[0] == 9: # pass 2
            self.gridPos = [0,0]
            self.stage1attackStep = 4
            return
        # currentRowType = self.gridPos[1] %  2
        self.gridPos[0] += 1
        self.gridPos[1] = 0 if self.distanceFromEnd == 0 else 4-self.distanceFromEnd
        self.distanceFromEnd = 0 if self.distanceFromEnd == 3 else self.distanceFromEnd + 1

    def printDebug(self):
        print(f"Search Mode: {self.isSearchMode}, Attack Mode: {self.isAttackMode}, Origin: {self.origin}, Direction: {self.direction}, Search Queue: {self.searchQueue}, Grid Position: {self.gridPos}")

    def reset(self):
        self.board = [["_" for _ in range(10)] for _ in range(10)]
        self.attempts = 0
        self.misses = 0
        self.hits = 0

        self.attackMemory = [[0 for _ in range(10)] for _ in range(10)]
        self.searchQueue = []
        self.isSearchMode = False
        self.isAttackMode = False
        self.origin = None
        self.direction = []
        self.stage1attackStep = 4
        self.gridPos = [0,3] # y,x
        self.distanceFromEnd = 2

    #TODO:
    # find fix for how a 2 boat can be perfectly between the diagonals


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
# bot = RandomBot(Battleship, 1)
# bot.setupBoard()

#smartRandomBot offensive testing
# bot = SmartRandomBot(Battleship,1)
# bot.setupBoard()

#gridHunterBot offensive testing
# bot = GridHunterBot(Battleship,1)
# bot.setupBoard()

#Bram8Biot offensive testing
bot = Bram8Bot(Battleship,1)
bot.setupBoard()

accuracyAvg = 0
attemptAvg = 0
runs = 10
for _ in range(runs):
    Battleship.reset()
    randomBot2 = RandomBot(Battleship, 2) # just for setup for player 2
    randomBot2.setupBoard()
    bot.reset()
    data = Tester.testOffensive(bot, visuals=True, delay=0.1, userStep=False, botDebug=True)
    # data = Tester.testOffensive(bot, visuals=False, delay=0.00, userStep=False, botDebug=False)
    # print(f"Test {_+1}/{str(runs)}")
    accuracyAvg += data['hits'] / data['attempts'] * 100
    attemptAvg += data['attempts']
print(f"Average accuracy: {accuracyAvg/runs:.2f}%")
print(f"Average attempts: {attemptAvg/runs:.2f}")