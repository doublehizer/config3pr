"""Декодирование и выполнение программы УВМ."""

import argparse

from .instructions import INSTRUCTION_SIZE, MAX_ADDRESS, MIN_UNSIGNED, Opcode
from .machine_code import decode_instruction
from .memory import Memory


def run_program(code: bytes) -> Memory:
    """Выполнить базовые команды в порядке их размещения в файле."""
    memory = Memory()
    registers = memory.registers
    for offset in range(0, len(code), INSTRUCTION_SIZE):
        command = decode_instruction(code, offset)
        opcode, b, c = command.opcode, command.b, command.c
        if opcode == Opcode.LOADI:
            registers[c] = b
        elif opcode == Opcode.LOAD:
            registers[b] = memory.read(c)
        elif opcode == Opcode.STORE:
            memory.write(c, registers[b])
        else:
            raise ValueError(f"команда {opcode.name} пока не реализована")
    return memory


def interpret(args: argparse.Namespace) -> None:
    """Выполнить машинный код и сохранить CSV-дамп памяти данных."""
    if not MIN_UNSIGNED <= args.start <= args.end <= MAX_ADDRESS:
        raise ValueError(f"требуется 0 <= начало <= конец <= {MAX_ADDRESS}")
    memory = run_program(args.binary.read_bytes())
    memory.write_dump(args.dump, args.start, args.end)
