from enum import StrEnum
from datetime import datetime
from pydantic import BaseModel, Field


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

Q4_2025_START = datetime(year=2025, month=10, day=1, hour=0, minute=0, second=0).timestamp()
Q4_2025_END = datetime(year=2025, month=12, day=31, hour=23, minute=59, second=59).timestamp()


class ArturicRecord(BaseModel):
    department: Department
    processor: Processor
    bin: Bin
    category: Category
    value: float = Field(gt=0)
    timestamp: float = Field(ge=Q4_2025_START, le=Q4_2025_END)
