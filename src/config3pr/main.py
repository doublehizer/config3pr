"""Учебная виртуальная машина. Вариант 12.

Этапы работы
1. Разобрать команды и представить каждую команду полями A, B и C.
2. Упаковать поля в машинную команду и записать двоичный файл.
3. Декодировать команды, выполнить обращения к памяти и создать CSV-дамп.

По возрастанию сложности
1. Разбор текста проще всего, у команд одинаковый синтаксис.
2. Упаковка требует точных сдвигов и правильного порядка байтов.
3. Интерпретатор сложнее всего, поскольку связывает декодирование,
   регистры, память данных и запись дампа.
"""

import argparse
from pathlib import Path

from .assembler import read_source, show_fields
from .machine_code import encode_instruction
from .interpreter import interpret


def assemble(args: argparse.Namespace) -> None:
    """Сохранить машинный код и напечатать байты по запросу."""
    instructions = read_source(args.source)
    encoded = [encode_instruction(command) for command in instructions]
    size = args.output.write_bytes(b"".join(encoded))
    if args.ir:
        show_fields(instructions)
    if args.test:
        for chunk in encoded:
            print(", ".join(f"0x{byte:02X}" for byte in chunk))
    print(f"Размер двоичного файла: {size} байт")


def build_parser() -> argparse.ArgumentParser:
    """Описать параметры командной строки."""
    parser = argparse.ArgumentParser(description="УВМ, вариант 12")
    commands = parser.add_subparsers(dest="command", required=True)

    assembler = commands.add_parser("assemble", help="ассемблирование")
    assembler.add_argument("source", type=Path, help="исходный файл")
    assembler.add_argument("output", type=Path, help="двоичный файл")
    assembler.add_argument("--test", action="store_true", help="показ байтов")
    assembler.add_argument("--ir", action="store_true", help="показ полей")
    assembler.set_defaults(handler=assemble)

    interpreter = commands.add_parser("run", help="выполнение программы")
    interpreter.add_argument("binary", type=Path, help="машинный код")
    interpreter.add_argument("dump", type=Path, help="выходной CSV-дамп")
    interpreter.add_argument("start", type=int, help="первый адрес дампа")
    interpreter.add_argument("end", type=int, help="последний адрес дампа")
    interpreter.set_defaults(handler=interpret)
    return parser


def main() -> None:
    """Запустить выбранную команду и вывести диагностику ошибок."""
    parser = build_parser()
    args = parser.parse_args()
    try:
        args.handler(args)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Ошибка: {error}\n")
