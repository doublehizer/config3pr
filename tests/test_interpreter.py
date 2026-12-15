"""Проверки исполнения и дампа памяти."""

import csv

from support import EXAMPLES, CliTest


class InterpreterTest(CliTest):
    """Проверить копирование, граничные значения и ошибки."""

    def run_example(self, example, start, end):
        """Собрать пример, исполнить и вернуть строки дампа в виде пар."""
        binary = self.work / "example.bin"
        dump = self.work / "memory.csv"
        self.cli("assemble", EXAMPLES / example, binary)
        self.cli("run", binary, dump, str(start), str(end))
        with dump.open(encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            self.assertEqual(reader.fieldnames, ["address", "value"])
            return [
                (int(row["address"]), int(row["value"])) for row in reader
            ]

    def test_copy_array(self):
        """Проверить исходный и скопированный массивы и пустые ячейки."""
        rows = self.run_example("copy.asm", 10, 23)
        expected = [17, 256, 511, 0, 0, 0, 0, 0, 0, 0, 17, 256, 511, 0]
        self.assertEqual(rows, list(zip(range(10, 24), expected)))

    def test_memory_boundary(self):
        """Проверить верхний адрес, регистр r63 и максимальную константу."""
        source = self.work / "boundary.asm"
        source.write_text(
            "loadi\tr63, 524287 ; максимум\nSTORE r63, 0xFFFFFFF\n",
            encoding="utf-8",
        )
        self.assertEqual(
            self.run_example(source, 268435455, 268435455),
            [(268435455, 524287)],
        )

    def test_unwritten_memory_reads_as_zero(self):
        """Чтение с пустого адреса перезаписывает значение регистра нулём."""
        source = self.work / "unwritten.asm"
        source.write_text(
            "LOADI r5, 14\nLOAD r5, 72\nSTORE r5, 1\n", encoding="utf-8",
        )
        self.assertEqual(self.run_example(source, 1, 1), [(1, 0)])

    def test_invalid_binary_and_dump_range(self):
        """Повреждённые команды и неверные диапазоны не создают дамп."""
        binary = self.work / "broken.bin"
        dump = self.work / "broken.csv"
        for code, start, end, diagnostic in (
            (b"\x00", "0", "1", "неполная команда"),
            (bytes.fromhex("1F 00 00 00 00"), "0", "1", "неизвестный код"),
            (b"", "4", "3", "требуется"),
            (b"", "0", "268435456", "требуется"),
            (b"", "-1", "3", "требуется"),
        ):
            with self.subTest(code=code, start=start, end=end):
                binary.write_bytes(code)
                result = self.cli("run", binary, dump, start, end, check=False)
                self.assertEqual(result.returncode, 1)
                self.assertIn(diagnostic, result.stderr)
                self.assertFalse(dump.exists())
