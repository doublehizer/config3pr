"""Разбор текста и вывод промежуточного представления."""

import re
from pathlib import Path

from .instructions import (
    MIN_UNSIGNED, OPERAND_COUNT, OPERAND_FIELDS, REGISTER_FIELD,
    Field, Instruction, Opcode,
)


def parse_operand(token: str, field: Field) -> int:
    """Прочитать операнд и проверить диапазон соответствующего поля."""
    token = token.strip()
    if field == REGISTER_FIELD:
        if not re.fullmatch(r"[rR][0-9]+", token):
            raise ValueError(f"ожидался регистр вида r0, получено {token!r}")
        value = int(token[1:])
    elif token.lower().startswith(("0x", "0b", "0o")):
        value = int(token, base=0)
    else:
        value = int(token)

    limit = (1 << field.width) - 1
    if not MIN_UNSIGNED <= value <= limit:
        raise ValueError(f"{field.kind}: {value} вне диапазона 0–{limit}")
    return value


def parse_instruction(line: str) -> Instruction:
    """Разобрать строку без комментария и вернуть поля A, B и C."""
    mnemonic, *arguments = line.split(maxsplit=1)
    try:
        opcode = Opcode[mnemonic.upper()]
    except KeyError:
        raise ValueError(f"неизвестная команда {mnemonic!r}") from None

    operands = arguments[0].split(",") if arguments else []
    if len(operands) != OPERAND_COUNT:
        raise ValueError("требуются два операнда через запятую")
    if opcode == Opcode.LOADI:
        operands.reverse()

    field_b, field_c = OPERAND_FIELDS[opcode]
    return Instruction(
        opcode, parse_operand(operands[0], field_b),
        parse_operand(operands[1], field_c),
    )


def read_source(path: Path) -> list[Instruction]:
    """Прочитать UTF-8-файл и сообщить номер строки при ошибке."""
    instructions = []
    for line_number, raw_line in enumerate(
        path.read_text(encoding="utf-8-sig").splitlines(), start=1,
    ):
        line = raw_line.partition(";")[0].strip()
        if not line:
            continue
        try:
            instructions.append(parse_instruction(line))
        except ValueError as error:
            raise ValueError(f"{path}:{line_number}: {error}") from None
    return instructions


def show_fields(instructions: list[Instruction]) -> None:
    """Напечатать поля в формате образцов из методички."""
    for command in instructions:
        print(f"A={command.opcode.value}, B={command.b}, C={command.c}")
