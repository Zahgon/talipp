import enum
from dataclasses import dataclass
from typing import List, Any

from talipp.indicator_util import has_valid_values
from talipp.indicators.Indicator import Indicator, InputModifierType
from talipp.input import SamplingPeriodType
from talipp.ohlcv import OHLCV


class SARTrend(enum.Enum):
    """`ParabolicSAR` trend."""

    UP = enum.auto()
    """Up trend."""

    DOWN = enum.auto()
    """Down trend."""


@dataclass
class ParabolicSARVal:
    """`ParabolicSAR` output type.

    Args:
        value: `SAR` value.
        trend: Actual trend.
        ep: Extreme point.
        accel_factor: Acceleration factor.
    """

    value: float = None
    trend: SARTrend = None
    ep: float = None
    accel_factor: float = None


class ParabolicSAR(Indicator):
    """Parabolic Stop And Reverse.

    Input type: [OHLCV][talipp.ohlcv.OHLCV]

    Output type: [ParabolicSARVal][talipp.indicators.ParabolicSAR.ParabolicSARVal]

    Args:
        init_accel_factor: Initial acceleration factor.
        accel_factor_inc: Acceleration factor increment.
        max_accel_factor: Maximum acceleration factor.
        input_values: List of input values.
        input_indicator: Input indicator.
        input_modifier: Input modifier.
        input_sampling: Input sampling type.
    """

    SAR_INIT_LEN = 5

    def __init__(self, init_accel_factor: float,
                 accel_factor_inc: float,
                 max_accel_factor: float,
                 input_values: List[OHLCV] = None,
                 input_indicator: Indicator = None,
                 input_modifier: InputModifierType = None,
                 input_sampling: SamplingPeriodType = None):
        super().__init__(input_modifier=input_modifier,
                         output_value_type=ParabolicSARVal,
                         input_sampling=input_sampling)

        self.init_accel_factor = init_accel_factor
        self.accel_factor_inc = accel_factor_inc
        self.max_accel_factor = max_accel_factor

        self.initialize(input_values, input_indicator)

    def _calculate_new_value(self) -> Any:
        pass
