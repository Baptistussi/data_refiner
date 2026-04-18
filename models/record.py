from enum import StrEnum
from datetime import datetime
from pydantic import BaseModel, Field, field_validator


class Department(StrEnum):
    MDR = "MDR"
    SA = "SA"
    WB = "WB"

class Processor(StrEnum):
    JAMES = "James.L"
    NORA = "Nora.K"
    ARTHUR = "Arthur.B"
    LENA = "Lena.P"
    FELIX = "Felix.G"
    VOSS = "Dr.Voss"
    CLARA = "Clara.M"

class Bin(StrEnum):
    GR = "GR" 	# Grief
    BL = "BL" 	# Bliss
    AX = "AX" 	# Anxiety
    SP = "SP" 	# Spite

class Category(StrEnum):  
    ALPHA = "alpha"
    BETA = "beta"
    GAMMA = "gamma"
    DELTA = "delta"

Q4_2025_START = datetime(year=2025, month=10, day=1, hour=0, minute=0, second=0)
Q4_2025_END = datetime(year=2025, month=12, day=31, hour=23, minute=59, second=59)


class ArturicRecord(BaseModel):
    department: Department
    processor: Processor
    bin: Bin
    category: Category
    value: float = Field(gt=0)
    timestamp: datetime = Field(ge=Q4_2025_START, le=Q4_2025_END)

    @field_validator('timestamp', mode='before')
    @classmethod
    def parse_custom_format(cls, value):
        if isinstance(value, int) or isinstance(value, float): # plain timestamp
            return value
        
        if isinstance(value, str):
            formats = [
                "%Y-%m-%d %H:%M:%S",
                "%Y-%m-%dT%H:%M:%S",
                "%d/%m/%Y %H:%M",
                "%Y-%m-%d",
            ]

            for fmt in formats:
                try:
                    return datetime.strptime(value, fmt)
                except ValueError:
                    continue
        
        raise ValueError(f"Invalid timestamp format: {value}")
