from . import BaseConverter

class WeightConverter:
    def __init__(self):
        self.units = ["Kilogram", "Gram", "Milligram", "Pound", "Ounce"]
        self.conversion_factors = {
            "Kilogram": 1.0,
            "Gram": 1000.0,
            "Milligram": 1000000.0,
            "Pound": 2.20462,
            "Ounce": 35.274
        }
        
    def get_units(self):
        return self.units
        
    def convert(self, value, from_unit, to_unit):
        if from_unit not in self.units or to_unit not in self.units:
            raise ValueError("Invalid unit")
            
        # Convert to base unit (Kilogram)
        base_value = value / self.conversion_factors[from_unit]
        
        # Convert from base unit to target unit
        result = base_value * self.conversion_factors[to_unit]
        
        return result
        
    def format_result(self, value, precision=2):
        return f"{value:.{precision}f}" 