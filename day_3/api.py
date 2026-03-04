from time import sleep, time

from config import API_BASE_URL, TIMEOUT
import requests
import logging
from config import API_BASE_URL, TIMEOUT,RETRY_COUNT

def get_coin_price(coin_name):
    coin = coin_name.lower()
    url = API_BASE_URL
    params = {
        'ids': coin,
        'vs_currencies': 'usd'
    }
    for attempt in range(1, 5+ 1):
        try:
            response = requests.get(url, params=params, timeout=int(TIMEOUT))
            if response.status_code == 200:
                data = response.json()
                logging.info(f"Successfully fetched price for {coin_name.upper()}")
                return data
            elif response.status_code == 404:
                logging.warning(f"Coin {coin_name.upper()} not found")
                print({"Error": "Coin not found"})
                return None
            elif response.status_code == 429:
                logging.warning("Too many requests. Please try again later.")
                print({"Error": "Too many requests. Please try again later."})
                print('press Ctrl+C to stop the program or wait for the next API call...')
                for i in range(10, 0, -1):
                    print(f"Next API call in {i} seconds...", end='\r')
                    time.sleep(1)
                    print(' ' * 50, end='\r')  # Clear the line before the next input prompt
            else:
                logging.error(f"API Error: {response.status_code}")
                return None
        except requests.exceptions.Timeout:
            logging.error("Request timed out. Retrying...")
            print("Request timed out. Retrying...")
        except requests.exceptions.ConnectionError:
            logging.error("Connection error. Retrying...")
            print("Connection error. Retrying...")
        except requests.exceptions.RequestException as e:
            logging.error(f"Request Exception: {str(e)}")
            print({"Request Exception": str(e)})
            return None
    logging.error(f"Failed to fetch price for {coin_name.upper()} after {RETRY_COUNT} attempts")
    return None
