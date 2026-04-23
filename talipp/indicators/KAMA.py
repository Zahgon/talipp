from typing import List, Any

from talipp.indicator_util import has_valid_values
from talipp.indicators.Indicator import Indicator, InputModifierType
from talipp.input import SamplingPeriodType


class KAMA(Indicator):
    """Kaufman's Adaptive Moving Average.

    Input type: `float`

    Output type: `float`

    Args:
        period: Volatility period.
        fast_ema_constant_period: Fast [EMA][talipp.indicators.EMA] smoothing factor.
        slow_ema_constant_period: Slow [EMA][talipp.indicators.EMA] smoothing factor.
        input_values: List of input values.
        input_indicator: Input indicator.
        input_modifier: Input modifier.
        input_sampling: Input sampling type.
    """

    def __init__(self, period: int,
                 fast_ema_constant_period: int,
                 slow_ema_constant_period: int,
                 input_values: List[float] = None,
                 input_indicator: Indicator = None,
                 input_modifier: InputModifierType = None,
                 input_sampling: SamplingPeriodType = None):
        super().__init__(input_modifier=input_modifier,
                         input_sampling=input_sampling)

        self.period = period

        self.fast_smoothing_constant = 2.0 / (fast_ema_constant_period + 1)
        self.slow_smoothing_constant = 2.0 / (slow_ema_constant_period + 1)

        self.volatility = []
        self.add_managed_sequence(self.volatility)

        self.initialize(input_values, input_indicator)

    def _calculate_new_value(self) -> Any:
        pass
