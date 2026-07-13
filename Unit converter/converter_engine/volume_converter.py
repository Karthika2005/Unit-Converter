from . import BaseConverter

class VolumeConverter:
    def __init__(self):
        self.units = ["Cubic Meter", "Liter", "Milliliter", "Cubic Centimeter", "Cubic Inch", "Cubic Foot", "Gallon", "Quart", "Pint", "Fluid Ounce"]
        self.conversion_factors = {
            "Cubic Meter": 1.0,
            "Liter": 1000.0,
            "Milliliter": 1000000.0,
            "Cubic Centimeter": 1000000.0,
            "Cubic Inch": 61023.7,
            "Cubic Foot": 35.3147,
            "Gallon": 264.172,
            "Quart": 1056.69,
            "Pint": 2113.38,
            "Fluid Ounce": 33814.0
        }
        
    def get_units(self):
        return self.units
        
    def convert(self, value, from_unit, to_unit):
        if from_unit not in self.units or to_unit not in self.units:
            raise ValueError("Invalid unit")
            
        # Convert to base unit (Cubic Meter)
        base_value = value / self.conversion_factors[from_unit]
        
        # Convert from base unit to target unit
        result = base_value * self.conversion_factors[to_unit]
        
        return result
        
    def format_result(self, value, precision=2):
        return f"{value:.{precision}f}" 