from enum import Enum


class MembershipFunctionType(Enum):
    Z_SPLINE = "Z-spline"
    S_SPLINE = "S-spline"
    BELL = "Bell"
    Z_LINE = "Z-line"
    S_LINE = "S-line"
    TRAPEZOIDAL = "Trapezoidal"

class MembershipFunctionCountParameters(Enum):
    Z_SPLINE = 2
    S_SPLINE = 2
    BELL = 4
    Z_LINE = 2
    S_LINE = 2
    TRAPEZOIDAL = 4


class VariableType(Enum):
    INPUT = "input"
    OUTPUT = "output"