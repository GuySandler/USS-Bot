A battleship game to play against a bot.

I kind of turned this into a "Coding Adventure" project inspired by Sebastian Lague

At the bottom of this program you can play vs a bot by choosing your bot and running the program or you can run your own bot demos (which are kind of satisfying)

Many of these bot logics are roughly taken from [this article](https://www.datagenetics.com/blog/december32011/) I found from a 10 year old reddit post

Bots:
- RandomBot: fully random ship placment, fully random attacks
    - I didn't have high hopes for this one. Statistically it should take 94.4 turns to clear out all ships
- SmartRandomBot: Random attack until it detects a ship, then it searches for it and goes down the entire ship
    - This has a cool animation but it spends a lot of time looking for a new target
- GridHunterBot: replaces SmartRandomBot's random search for targets with going down a grid
    - This was a tiny change and it improved by so much. has issues where it needs a second pass which wastes a lot
- DiagonalBot: kind of like grid but it does diagonals where it hunts with a gap of 3 spaces
    - This was doing really well until I realized that sometimes is has an edge case with ships touching


Methodology:
- All bots use the same autoTester script and format
- I run 1 test: Offensive vs random
- Each attempt is 1000 runs each with a uniquely random board
- All results are up to around +- 1.5

Stats:
- RandomBot:
    - Offensive vs Random: 
        - Accuracy: 17.85%
        - Avg Attempts to Win: 95.48/100
- SmartRandomBot:
    - Offensive vs Random:
        - Accuracy: 25.62%
        - Avg Attempts to Win: 69.90/100 
- GridHunterBot:
    - Offensive vs Random:
        - Accuracy: 27.91%
        - Avg Attempts to Win: 62.35/100
        - GridHunterBot:
- DiagonalBot:
    - Offensive vs Random:
        - Accuracy: 23.40%
        - Avg Attempts to Win: 75.77/100