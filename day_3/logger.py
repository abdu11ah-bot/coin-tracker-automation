import logging

def setup_logger():
    logging.basicConfig(
        filename='coin_price_tracker.log',
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )