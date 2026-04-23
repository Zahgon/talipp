from abc import ABCMeta, abstractmethod
from collections.abc import MutableSequence, Sequence
from typing import List, Any, Callable, Union, Type
from warnings import warn

from talipp.exceptions import TalippException
from talipp.indicator_util import has_valid_values
from talipp.input import SamplingPeriodType, Sampler

ListAny = List[Any]
ManagedSequenceType = Union['Indicator', MutableSequence]
InputModifierType = Callable[..., Any]


class Indicator(Sequence):
    """Base indicator class.

    Args:
        input_modifier: Input modifier.
        output_value_type: Output value type.
        input_sampling: Input sampling type.
    """

    __metaclass__ = ABCMeta

    def __init__(self,
                 input_modifier: InputModifierType = None,
                 output_value_type: Type = float,
                 input_sampling: SamplingPeriodType = None):
        self.input_modifier = input_modifier
        self.output_value_type = output_value_type
        self.input_sampler: Sampler = None
        if input_sampling is not None:
            self.input_sampler = Sampler(input_sampling)

        self.input_values: ListAny = []
        self.output_values: ListAny = []
        self.managed_sequences: List[ManagedSequenceType] = []
        self.sub_indicators: List[Indicator] = []
        self.output_listeners: List[Indicator] = []

    @abstractmethod
    def _calculate_new_value(self) -> Any:
        pass

    def __getitem__(self, index):
        return self.output_values[index]

    def __len__(self):
        return len(self.output_values)

    def __str__(self):
        return str(self.output_values)

    def add_sub_indicator(self, indicator: 'Indicator') -> None:
        pass

    def add_managed_sequence(self, lst: ManagedSequenceType) -> None:
        pass

    def initialize(self, input_values: ListAny = None, input_indicator: 'Indicator' = None) -> None:
        pass

    def add_input_value(self, value: Any) -> None:
        """**Deprecated.** Use [add][talipp.indicators.Indicator.Indicator.add] method instead.

        Add a new input value.

        Args:
            value: Value to be added.
        """
        pass

    def add(self, value: Any) -> None:
        """Add a new input value.

        Args:
            value: Value to be added.
        """
        pass

    def update_input_value(self, value: Any) -> None:
        """**Deprecated.** Use [update][talipp.indicators.Indicator.Indicator.update] method instead.

        Update the last input value.

        Args:
            value: Value to be used.
        """
        pass

    def update(self, value: Any) -> None:
        """Update the last input value.

        Args:
            value: Value to be used.
        """
        pass

    def remove_input_value(self) -> None:
        """**Deprecated.** Use [remove][talipp.indicators.Indicator.Indicator.remove] method instead.

        Remove the last input value.
        """
        pass

    def remove(self) -> None:
        """Remove the last input value."""
        pass

    def _add_to_output_values(self, value: Any) -> None:
        pass

    def _remove_output_value(self) -> None:
        pass

    def _remove_custom(self) -> None:
        pass

    def remove_all(self) -> None:
        """Remove all input values."""
        pass

    def _remove_all_custom(self) -> None:
        pass

    def purge_oldest(self, size: int) -> None:
        """Purge old input values.

        Args:
            size: number of oldest input values to be purged.
        """
        pass

    def _purge_oldest_output_value(self, size: int) -> None:
        pass

    def _purge_oldest_custom(self, size: int) -> None:
        pass

    def set_input_values(self, input_values: ListAny, initialize: bool = True) -> None:
        pass

    def add_output_listener(self, listener: 'Indicator') -> None:
        pass

    def get_output_value_type(self):
        return self.output_value_type
