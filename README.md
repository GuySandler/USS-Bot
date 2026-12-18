A battleship game to play against a bot.

I kind of turned this into a "Coding Adventure" project inspired by Sebastian Lague


I plan on making bot logic from [this article](https://www.datagenetics.com/blog/december32011/) I found from a 10 year old reddit post

Bots:
- RandomBot: fully random ship placment, fully random attacks
    - I didn't have high hopes for this one. Statistically it should take 94.4 turns to clear out all ships
- SmartRandomBot: Random attack until it detects a ship, then it searches for it and goes down the entire ship
    - This has a cool animation but it spends a lot of time looking for a new target
- GridHunterBot: replaces SmartRandomBot's random search for targets with going down a grid
    - This was a tiny change and it improved by so much


Methodology:
- All bots use the same autoTester script and format
- I run 1 test: Offensive vs random
- Each attempt is 100000 runs

Stats:
<!-- todo, switch to table -->
- RandomBot: (note: it's random, these can vary by like +-2% or +-7 attempts)
    - Offensive vs Random: 
        - Accuracy: 17.00%
        - Avg Attempts to Win: 100/100
- SmartRandomBot: (note: it's random, these can vary by like +-2% or +-7 attempts)
    - Offensive vs Random:
        - Accuracy: 22.08%
        - Avg Attempts to Win: 77/100 
- GridHunterBot:
    - Offensive vs Random:
        - Accuracy: 30.36%
        - Avg Attempts to Win: 56/100 (wow!)