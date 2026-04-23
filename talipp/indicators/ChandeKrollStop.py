from dataclasses import dataclass
from typing import List, Any

from talipp.indicator_util import has_valid_values
from talipp.indicators import ATR
from talipp.indicators.Indicator import Indicator, InputModifierType
from talipp.input import SamplingPeriodType
from talipp.ohlcv import OHLCV


@dataclass
class ChandeKrollStopVal:
    """`ChandeKrollStop` output type.

        Args:
            short_stop: Stop price for shorts.
            long_stop: Stop price for longs.
        """

    short_stop: float = None
    long_stop: float = None


class ChandeKrollStop(Indicator):
    """Chande Kroll Stop.

    Input type: [OHLCV][talipp.ohlcv.OHLCV]

    Output type: [ChandeKrollStopVal][talipp.indicators.ChandeKrollStop.ChandeKrollStopVal]

    Args:
        atr_period: ATR period.
        atr_mult: ATR multiplier.
        input_values: List of input values.
        input_indicator: Input indicator.
        input_modifier: Input modifier.
        input_sampling: Input sampling type.
    """

    def __init__(self, atr_period: int,
                 atr_mult: float,
                 period: int,
                 input_values: List[OHLCV] = None,
                 input_indicator: Indicator = None,
                 input_modifier: InputModifierType = None,
                 input_sampling: SamplingPeriodType = None):
        super().__init__(input_modifier=input_modifier,
                         output_value_type=ChandeKrollStopVal,
                         input_sampling=input_sampling)

        self.atr_period = atr_period
        self.atr_mult = atr_mult
        self.period = period

        self.atr = ATR(atr_period)
        self.add_sub_indicator(self.atr)

        self.high_stop_list = []
        self.low_stop_list = []
        self.add_managed_sequence(self.high_stop_list)
        self.add_managed_sequence(self.low_stop_list)

        self.initialize(input_values, input_indicator)

    def _calculate_new_value(self) -> Any:
        pass
