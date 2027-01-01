import unittest
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

spec = spec_from_file_location(
    "todo",
    Path(__file__).resolve().parents[1] / "005_yapilacaklar_listesi.py",
)
module = module_from_spec(spec)
spec.loader.exec_module(module)


class TaskValidationTests(unittest.TestCase):
    def test_trims_task_text(self):
        self.assertEqual(module.normalize_task("  Finish tests  "), "Finish tests")

    def test_rejects_empty_and_non_string_values(self):
        self.assertIsNone(module.normalize_task(""))
        self.assertIsNone(module.normalize_task("   "))
        self.assertIsNone(module.normalize_task(None))

    def test_rejects_oversized_tasks(self):
        with self.assertRaises(ValueError):
            module.normalize_task("x" * 201)


if __name__ == "__main__":
    unittest.main()
