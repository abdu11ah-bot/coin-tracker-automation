import csv
import os
from datetime import datetime
import logging
import config

CSV_FILE = config.CSV_FILE



def save_to_csv(coin,price):
    file_exists = os.path.isfile(CSV_FILE)
    try:
        with open(CSV_FILE, mode='a', newline='') as file:
            writer = csv.writer(file)
            #write headers only once if the file is empty
            if not file_exists:
                writer.writerow(['timestamp', 'coin', 'price'])  # Write headers if the file is new
            writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), coin.upper(), price]) 
        logging.info(f"Saved price for {coin.upper()} to CSV")
    except Exception as e:
        logging.error(f"Error saving to CSV: {e}")   
        