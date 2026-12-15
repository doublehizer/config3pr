"""Пятибайтовое машинное представление команд."""

from .instructions import (
    BYTE_ORDER, INSTRUCTION_SIZE, OPCODE_WIDTH, OPERAND_FIELDS,
    Instruction,
)


def encode_instruction(command: Instruction) -> bytes:
    """Упаковать поля A, B и C в пять байтов младшим байтом вперёд."""
    field_b, _ = OPERAND_FIELDS[command.opcode]
    value = command.opcode.value
    value |= command.b << OPCODE_WIDTH
    value |= command.c << (OPCODE_WIDTH + field_b.width)
    return value.to_bytes(INSTRUCTION_SIZE, byteorder=BYTE_ORDER)
