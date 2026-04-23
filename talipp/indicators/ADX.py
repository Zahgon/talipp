from dataclasses import dataclass
from typing import List, Any

from talipp.indicator_util import has_valid_values, previous_if_exists
from talipp.indicators.ATR import ATR
from talipp.indicators.Indicator import Indicator, InputModifierType
from talipp.input import SamplingPeriodType
from talipp.ohlcv import OHLCV


@dataclass
class ADXVal:
    """`ADX` output type.

    Args:
        adx: ADX.
        plus_di: Plus Directional Movement.
        minus_di: Minus Directional Movement.
    """

    adx: float = None
    plus_di: float = None
    minus_di: float = None


class ADX(Indicator):
    """Average Directional Index.

    Input type: [OHLCV][talipp.ohlcv.OHLCV]

    Output type: [ADXVal][talipp.indicators.ADX.ADXVal]

    Args:
        di_period: Directional Index period.
        adx_period: Average Directional Index period.
        input_values: List of input values.
        input_indicator: Input indicator.
        input_modifier: Input modifier.
        input_sampling: Input sampling type.
    """

    def __init__(self, di_period: int,
                 adx_period: int,
                 input_values: List[OHLCV] = None,
                 input_indicator: Indicator = None,
                 input_modifier: InputModifierType = None,
                 input_sampling: SamplingPeriodType = None):
        super().__init__(input_modifier=input_modifier,
                         output_value_type=ADXVal,
                         input_sampling=input_sampling)

        self.di_period = di_period
        self.adx_period = adx_period

        self.atr = ATR(di_period)
        self.add_sub_indicator(self.atr)

        # plus directional movement
        self.pdm = []
        # minus directional movement
        self.mdm = []

        self.add_managed_sequence(self.pdm)
        self.add_managed_sequence(self.mdm)

        # smoothed plus directional movement
        self.spdm = []
        # smoothed minus directional movement
        self.smdm = []

        self.add_managed_sequence(self.spdm)
        self.add_managed_sequence(self.smdm)

        # plus directional index
        self.pdi = []
        # minus directional index
        self.mdi = []

        self.add_managed_sequence(self.pdi)
        self.add_managed_sequence(self.mdi)

        # directional index
        self.dx = []
        self.add_managed_sequence(self.dx)

        self.initialize(input_values, input_indicator)

    def _calculate_new_value(self) -> Any:
        pass
