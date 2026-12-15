"""Сравнение с эталонными байтами."""

from support import EXAMPLES, CliTest


SPEC_BYTES = [
    "0x40, 0x2C, 0x00, 0x02, 0x00",
    "0x2C, 0x3B, 0x1C, 0x00, 0x00",
    "0x87, 0x28, 0x1D, 0x00, 0x00",
    "0x86, 0x31, 0x01, 0x00, 0x00",
]


class MachineCodeTest(CliTest):
    """Проверить двоичную трансляцию."""

    def test_spec_bytes(self):
        """Сверить экранный вывод и файл с эталонными машинными байтами."""
        output = self.work / "spec.bin"
        result = self.cli("assemble", EXAMPLES / "spec.asm", output, "--test")
        self.assertEqual(result.stdout.splitlines()[:-1], SPEC_BYTES)
        self.assertEqual(result.stdout.splitlines()[-1],
                         "Размер двоичного файла: 20 байт")
        reference = bytes.fromhex("40 2C 00 02 00 2C 3B 1C 00 00 "
                                  "87 28 1D 00 00 86 31 01 00 00")
        self.assertEqual(output.read_bytes(), reference)
