import enum
from dataclasses import dataclass
from typing import List, Any

from talipp.indicator_util import has_valid_values
from talipp.indicators.ATR import ATR
from talipp.indicators.Indicator import Indicator, InputModifierType
from talipp.input import SamplingPeriodType
from talipp.ohlcv import OHLCV


class Trend(enum.Enum):
    """`SuperTrend` trend."""

    UP = enum.auto()
    """Up trend."""

    DOWN = enum.auto()
    """Down trend."""


@dataclass
class SuperTrendVal:
    """`SuperTrend` output type.

    Args:
        value: `SuperTrend` value.
        trend: `SuperTrend` trend.
    """
    value: float = None
    trend: Trend = None


class SuperTrend(Indicator):
    """SuperTrend.

    Input type: [OHLCV][talipp.ohlcv.OHLCV]

    Output type: [SuperTrendVal][talipp.indicators.SuperTrend.SuperTrendVal]

    Args:
        atr_period: [ATR][talipp.indicators.ATR] period.
        mult: ATR multiplier.
        input_values: List of input values.
        input_indicator: Input indicator.
        input_modifier: Input modifier.
        input_sampling: Input sampling type.
    """

    def __init__(self, atr_period: int,
                 mult: int,
                 input_values: List[OHLCV] = None,
                 input_indicator: Indicator = None,
                 input_modifier: InputModifierType = None,
                 input_sampling: SamplingPeriodType = None):
        super().__init__(input_modifier=input_modifier,
                         output_value_type=SuperTrendVal,
                         input_sampling=input_sampling)

        self.atr = ATR(atr_period)
        self.mult = mult

        # final upper band
        self.fub = []
        # final lower band
        self.flb = []

        self.add_sub_indicator(self.atr)
        self.add_managed_sequence(self.fub)
        self.add_managed_sequence(self.flb)

        self.initialize(input_values, input_indicator)

    def _calculate_new_value(self) -> Any:
        pass
