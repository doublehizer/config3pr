"""Общие средства запуска CLI в изолированных каталогах."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "src" / "uvm.py"
EXAMPLES = ROOT / "examples"


class CliTest(unittest.TestCase):
    """Подготовить каталог и запуск команд для каждого теста."""

    def setUp(self):
        """Создать временный каталог для файлов каждого теста."""
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.work = Path(directory.name)

    def cli(self, *args, check=True):
        """Запустить CLI с проверкой кода возврата по умолчанию."""
        return subprocess.run(
            [sys.executable, SCRIPT, *args],
            capture_output=True, text=True, check=check,
        )
