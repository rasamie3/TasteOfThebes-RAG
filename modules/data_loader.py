import requests
import logging
import os
from dotenv import load_dotenv
from rag_restaurants import config

load_dotenv()

TOT_API_KEY = os.getenv("TOT_API_KEY")


logger = logging.getLogger(__name__)

def fetch_restaurant_data():
    """Fetch restaurant data from API."""
    if not TOT_API_KEY:
        raise ValueError("Environment variable TOT_API_KEY is not set")
    
    params = {"key": TOT_API_KEY}

    print(config.API_URL)
    response = requests.get(config.API_URL, params=params)
    
    response.raise_for_status()
    data = response.json()
    logger.info("Fetched %d restaurants", len(data))
    return data


# fetch_restaurant_data()