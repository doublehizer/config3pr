"""Регистры, разреженная память данных и CSV-дамп."""

import csv
from pathlib import Path

from .instructions import REGISTER_COUNT


INITIAL_VALUE = 0


class Memory:
    """Хранить регистры и ячейки данных отдельно от байтов программы."""

    def __init__(self) -> None:
        """Создать пустую память и обнулить регистры."""
        self.registers = [INITIAL_VALUE] * REGISTER_COUNT
        self.cells: dict[int, int] = {}

    def read(self, address: int) -> int:
        """Прочитать ячейку, возвращая ноль для незаписанного адреса."""
        return self.cells.get(address, INITIAL_VALUE)

    def write(self, address: int, value: int) -> None:
        """Сохранить значение по адресу памяти данных."""
        self.cells[address] = value

    def write_dump(self, path: Path, start: int, end: int) -> None:
        """Сохранить указанный диапазон адресов с обеими границами."""
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(("address", "value"))
            writer.writerows(
                (address, self.read(address))
                for address in range(start, end + 1)
            )
