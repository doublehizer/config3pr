"""Пятибайтовое машинное представление команд."""

from .instructions import (
    BYTE_ORDER, INSTRUCTION_SIZE, OPCODE_WIDTH, OPERAND_FIELDS,
    Instruction, Opcode,
)


def encode_instruction(command: Instruction) -> bytes:
    """Упаковать поля A, B и C в пять байтов младшим байтом вперёд."""
    field_b, _ = OPERAND_FIELDS[command.opcode]
    value = command.opcode.value
    value |= command.b << OPCODE_WIDTH
    value |= command.c << (OPCODE_WIDTH + field_b.width)
    return value.to_bytes(INSTRUCTION_SIZE, byteorder=BYTE_ORDER)


def decode_instruction(code: bytes, offset: int) -> Instruction:
    """Извлечь следующую команду из памяти команд по смещению."""
    chunk = code[offset:offset + INSTRUCTION_SIZE]
    if len(chunk) != INSTRUCTION_SIZE:
        raise ValueError(f"неполная команда по смещению {offset}")
    value = int.from_bytes(chunk, byteorder=BYTE_ORDER)
    opcode_value = value & ((1 << OPCODE_WIDTH) - 1)
    try:
        opcode = Opcode(opcode_value)
    except ValueError:
        raise ValueError(
            f"неизвестный код операции {opcode_value} по смещению {offset}"
        ) from None

    field_b, field_c = OPERAND_FIELDS[opcode]
    b = (value >> OPCODE_WIDTH) & ((1 << field_b.width) - 1)
    c_shift = OPCODE_WIDTH + field_b.width
    c = (value >> c_shift) & ((1 << field_c.width) - 1)
    return Instruction(opcode, b, c)
