A battleship game to play against a bot.

I kind of turned this into a "Coding Adventure" project inspired by Sebastian Lague


I plan on making bot logic from [this article](https://www.datagenetics.com/blog/december32011/) I found from a 10 year old reddit post

Bots:
- RandomBot: fully random ship placment, fully random attacks
    - I didn't have high hopes for this one. Statistically it should take 94.4 turns to clear out all ships


Methodology:
- All bots use the same autoTester script and format
- I run 1 test: Offensive vs random
- Each attempt is 1000000 runs

Stats:
<!-- todo, switch to table -->
- RandomBot: (note: it's random, these can vary by like +-2% or +-7 attempts)
    - Offensive vs Random: 
        - Accuracy: 17.00%
        - Attempts: 100/100