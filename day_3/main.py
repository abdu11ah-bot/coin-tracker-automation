from datetime import datetime
import logging

from logger import setup_logger
from api import get_coin_price
from utils import save_to_csv

def main():
    setup_logger()
    print("Welcome to the Coin Price Tracker!")
    print("Type 'help' for instructions or 'exit' to quit.")
    
    while True:
        coin_name = input("Enter the coin name: ").lower()
        
        if not coin_name:
            print("Please enter a valid coin name.")
            continue
        elif coin_name == "exit":
            print("Exiting the program.")
            break
        elif coin_name == "help":
            print("To get the exchange rate of a coin, simply enter the coin name (e.g., 'bitcoin', 'ethereum').")
            print("To exit the program, type 'exit'.")
            continue
        
        print("=" * 50)
        print (f'Current time: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')        
        print(f'Exchange rate for {coin_name.upper()}:')
        print("=" * 50)
        
        exchange_rate = get_coin_price(coin_name)
        if exchange_rate:
            if "usd" in exchange_rate.get(coin_name, {}):
                price = exchange_rate[coin_name]['usd']
                print(f'1 {coin_name.upper()} = {price} USD')
                save_to_csv(coin_name, price)
            else:
                print(f"USD price not found for {coin_name.upper()}.")
        else:
            print(f"Failed to fetch price for {coin_name.upper()}.")
        print("=" * 50)

        
if __name__ == "__main__":
    main()