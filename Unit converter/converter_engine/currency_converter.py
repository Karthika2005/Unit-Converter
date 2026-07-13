from . import BaseConverter
import requests
from datetime import datetime, timedelta

class CurrencyConverter:
    def __init__(self):
        self.units = ["USD", "EUR", "GBP", "JPY", "AUD", "CAD", "CHF", "CNY", "INR", "BRL", "BDT"]
        self.exchange_rates = {}
        self.last_update = None
        self.update_interval = timedelta(hours=1)
        
    def get_units(self):
        return self.units
        
    def update_rates(self):
        try:
            # Check if we need to update
            if (self.last_update is None or 
                datetime.now() - self.last_update > self.update_interval):
                
                # Get rates from API (using USD as base)
                response = requests.get(
                    "https://api.exchangerate-api.com/v4/latest/USD",
                    timeout=5
                )
                data = response.json()
                
                if response.status_code == 200:
                    self.exchange_rates = data["rates"]
                    self.last_update = datetime.now()
                else:
                    raise ValueError("Failed to fetch exchange rates")
                    
        except Exception as e:
            # If API fails, use some default rates
            self.exchange_rates = {
                "USD": 1.0,
                "EUR": 0.92,
                "GBP": 0.79,
                "JPY": 151.62,
                "AUD": 1.52,
                "CAD": 1.36,
                "CHF": 0.90,
                "CNY": 7.23,
                "INR": 83.12,
                "BRL": 5.05,
                "BDT": 109.50 
            }
            self.last_update = datetime.now()
            
    def convert(self, value, from_unit, to_unit):
        if from_unit not in self.units or to_unit not in self.units:
            raise ValueError("Invalid currency")
            
        # Update rates if needed
        self.update_rates()
        
        # Convert to USD first (base currency)
        usd_value = value / self.exchange_rates[from_unit]
        
        # Convert from USD to target currency
        result = usd_value * self.exchange_rates[to_unit]
        
        return result
        
    def format_result(self, value, precision=2):
        return f"{value:.{precision}f}" 