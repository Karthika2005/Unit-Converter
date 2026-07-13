class AreaConverter:
    def __init__(self):
        self.units = ["Square Meter", "Square Kilometer", "Square Centimeter", "Square Millimeter", "Square Mile", "Square Yard", "Square Foot", "Square Inch", "Acre", "Hectare"]
        self.conversion_factors = {
            "Square Meter": 1.0,
            "Square Kilometer": 0.000001,
            "Square Centimeter": 10000.0,
            "Square Millimeter": 1000000.0,
            "Square Mile": 0.000000386102,
            "Square Yard": 1.19599,
            "Square Foot": 10.7639,
            "Square Inch": 1550.0,
            "Acre": 0.000247105,
            "Hectare": 0.0001
        }
        
    def get_units(self):
        return self.units
        
    def convert(self, value, from_unit, to_unit):
        if from_unit not in self.units or to_unit not in self.units:
            raise ValueError("Invalid unit")
            
        # Convert to base unit (Square Meter)
        base_value = value / self.conversion_factors[from_unit]
        
        # Convert from base unit to target unit
        result = base_value * self.conversion_factors[to_unit]
        
        return result
        
    def format_result(self, value, precision=2):
        return f"{value:.{precision}f}" 