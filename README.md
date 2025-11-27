# Price Tracking Bot
A small Python project I created to better understand how parsers and automatic price tracking work.
The idea: the bot visits a product page, looks at the price, and reports if it has changed.

--------

# What's already working

- Parsing the product page
- Getting the name and price
- Saving history to a file
- Searching for price changes
- Outputting clear messages to the console

---------

# How it works

The approximate flow is as follows:

1. The bot opens the page
2. Gets the price
3. Compares it to the previous price
4. If the price has changed, it reports it

---------

# Project Structure

main.py # starting point
parser.py # website parsing
checker.py # price comparison
storage.py # working with files
config.py # settings
data/prices.json # price history