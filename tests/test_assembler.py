"""Проверки разбора команд."""

from support import EXAMPLES, CliTest


SPEC_FIELDS = [
    "A=0, B=354, C=2",
    "A=12, B=25, C=903",
    "A=7, B=4, C=933",
    "A=6, B=12, C=38",
]


class AssemblerTest(CliTest):
    """Проверить поля и ошибки разбора."""

    def test_spec_fields(self):
        """Сверить поля всех четырёх команд со спецификацией."""
        result = self.cli(
            "assemble", EXAMPLES / "spec.asm", self.work / "spec.bin", "--ir",
        )
        self.assertEqual(result.stdout.splitlines()[:-1], SPEC_FIELDS)

    def test_invalid_operands(self):
        """Проверить ошибки синтаксиса и выхода за границы полей."""
        source = self.work / "wrong.asm"
        for instruction in (
            "JUMP r1, 0", "LOAD r1 20", "STORE r64, 0",
            "LOADI r0, 524288", "LOAD r3, 268435456", "LOAD r1, -1",
        ):
            with self.subTest(instruction=instruction):
                source.write_text(f"; тест\n{instruction}\n", encoding="utf-8")
                result = self.cli(
                    "assemble", source, self.work / "wrong.bin", check=False,
                )
                self.assertEqual(result.returncode, 1)
                self.assertIn(f"{source}:2:", result.stderr)
                self.assertFalse((self.work / "wrong.bin").exists())
