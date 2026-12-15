"""Форматы команд, номера операций и ограничения полей."""

from dataclasses import dataclass
from enum import IntEnum


OPERAND_COUNT = 2
OPCODE_WIDTH = 5
INSTRUCTION_SIZE = 5
BYTE_ORDER = "little"
MIN_UNSIGNED = 0


class Opcode(IntEnum):
    """Коды операций из поля A."""

    LOADI = 0
    LOAD = 12
    STORE = 7
    BITREV = 6


@dataclass(frozen=True)
class Field:
    """Название и разрядность поля машинной команды."""

    kind: str
    width: int


REGISTER_FIELD = Field("регистр", 6)
CONSTANT_FIELD = Field("константа", 19)
ADDRESS_FIELD = Field("адрес памяти", 28)
REGISTER_COUNT = 1 << REGISTER_FIELD.width
MAX_ADDRESS = (1 << ADDRESS_FIELD.width) - 1
OPERAND_FIELDS = {
    Opcode.LOADI: (CONSTANT_FIELD, REGISTER_FIELD),
    Opcode.LOAD: (REGISTER_FIELD, ADDRESS_FIELD),
    Opcode.STORE: (REGISTER_FIELD, ADDRESS_FIELD),
    Opcode.BITREV: (REGISTER_FIELD, REGISTER_FIELD),
}


@dataclass(frozen=True)
class Instruction:
    """Промежуточное представление одной команды в порядке полей A, B, C."""

    opcode: Opcode
    b: int
    c: int
