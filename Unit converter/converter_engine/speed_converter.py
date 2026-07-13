from . import BaseConverter

class SpeedConverter:
    def __init__(self):
        self.units = ["Meter per Second", "Kilometer per Hour", "Mile per Hour", "Foot per Second", "Knot"]
        self.conversion_factors = {
            "Meter per Second": 1.0,
            "Kilometer per Hour": 3.6,
            "Mile per Hour": 2.23694,
            "Foot per Second": 3.28084,
            "Knot": 1.94384
        }
        
    def get_units(self):
        return self.units
        
    def convert(self, value, from_unit, to_unit):
        if from_unit not in self.units or to_unit not in self.units:
            raise ValueError("Invalid unit")
            
        # Convert to base unit (Meter per Second)
        base_value = value / self.conversion_factors[from_unit]
        
        # Convert from base unit to target unit
        result = base_value * self.conversion_factors[to_unit]
        
        return result
        
    def format_result(self, value, precision=2):
        return f"{value:.{precision}f}" 