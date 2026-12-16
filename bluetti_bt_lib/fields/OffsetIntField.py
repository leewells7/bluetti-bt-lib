from .UIntField import UIntField
from .FieldName import FieldName

class OffsetIntField(UIntField):
    def __init__(
        self,
        name: FieldName,
        address: int,
        offset: int = 0,
        multiplier: float = 1,
        min: int | None = None,
        max: int | None = None,
    ):
        super().__init__(name, address, multiplier=multiplier, min=min, max=max)
        self.offset = offset

    def parse(self, data: bytes) -> int:
        val = super().parse(data)
        return val - self.offset if val >= 20 else val

    def in_range(self, value: int) -> bool:
        if self.min is not None and self.min > value:
            return False
        if self.max is not None and self.max < value:
            return False
        return True

