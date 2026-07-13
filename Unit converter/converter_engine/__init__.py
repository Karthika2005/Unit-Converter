from abc import ABC, abstractmethod
from typing import Dict, List, Tuple

class BaseConverter(ABC):
    def __init__(self):
        self.units: Dict[str, float] = {}
        
    @abstractmethod
    def convert(self, value: float, from_unit: str, to_unit: str) -> float:
        #Convert a value from one unit to another
        pass
        
    @abstractmethod
    def get_units(self) -> List[str]:
        #Get list of available units
        return list(self.units.keys())
        
    def validate_units(self, from_unit: str, to_unit: str) -> Tuple[bool, str]:
        #Validate that the units exist and are compatible
        if from_unit not in self.units:
            return False, f"Invalid from unit: {from_unit}"
        if to_unit not in self.units:
            return False, f"Invalid to unit: {to_unit}"
        return True, ""
        
    def format_result(self, value: float, precision: int = 4) -> str:
        #Format the result with specified precision
        return f"{value:.{precision}f}" 