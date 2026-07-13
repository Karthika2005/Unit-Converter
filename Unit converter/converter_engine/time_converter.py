from . import BaseConverter

class TimeConverter:
    def __init__(self):
        self.units = ["Second", "Minute", "Hour", "Day", "Week", "Month", "Year"]
        self.conversion_factors = {
            "Second": 1.0,
            "Minute": 60.0,
            "Hour": 3600.0,
            "Day": 86400.0,
            "Week": 604800.0,
            "Month": 2592000.0,  # 30 days
            "Year": 31536000.0   # 365 days
        }
        
    def get_units(self):
        return self.units
        
    def convert(self, value, from_unit, to_unit):
        if from_unit not in self.units or to_unit not in self.units:
            raise ValueError("Invalid unit")
            
        # Convert to base unit (Second)
        base_value = value * self.conversion_factors[from_unit]
        
        # Convert from base unit to target unit
        result = base_value / self.conversion_factors[to_unit]
        
        return result
        
    def format_result(self, value, precision=2):
        return f"{value:.{precision}f}" 