import requests
from requests.exceptions import RequestException, Timeout
from utils import log_info, log_warn, log_error

class DataFetcher:
    BASE_URL = "https://jsonplaceholder.typicode.com"

    def __init__(self, timeout=10):
        self.timeout = timeout
        self.session = requests.Session()

    def fetch(self, resource: str, limit: int = None):
        """Fetches data from the specified JSONPlaceholder endpoint."""
        url = f"{self.BASE_URL}/{resource}"
        params = {}
        if limit:
            params['_limit'] = limit

        log_info(f"Fetching {resource} from {url}...")
        
        try:
            response = self.session.get(url, params=params, timeout=self.timeout)
            response.raise_for_status() # Raise HTTPError for bad responses (4xx or 5xx)
            
            data = response.json()
            log_info(f"Successfully fetched {len(data)} items.")
            return data
            
        except Timeout:
            log_error(f"Request to {url} timed out after {self.timeout} seconds.")
            return None
        except RequestException as e:
            log_error(f"An error occurred while fetching data: {e}")
            return None
