import hashlib
import tempfile
import unittest
from pathlib import Path

from duplicate_finder import file_hash, find_duplicates


class DuplicateFinderTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)

    def write(self, name, content):
        path = self.folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        return path

    def test_hash(self):
        path = self.write("sample.txt", b"hello")
        self.assertEqual(file_hash(path), hashlib.sha256(b"hello").hexdigest())

    def test_duplicates_in_nested_folder(self):
        a = self.write("a.txt", b"same content")
        b = self.write("nested/renamed.txt", b"same content")
        self.write("unique.txt", b"unique content")
        groups = find_duplicates(self.folder)
        self.assertEqual(len(groups), 1)
        self.assertEqual(set(next(iter(groups.values()))), {a, b})

    def test_same_size_different_contents(self):
        self.write("a.txt", b"ABC")
        self.write("b.txt", b"XYZ")
        self.assertEqual(find_duplicates(self.folder), {})

    def test_ignores_empty_files(self):
        self.write("empty1.txt", b"")
        self.write("empty2.txt", b"")
        self.assertEqual(find_duplicates(self.folder), {})

    def test_no_files(self):
        self.assertEqual(find_duplicates(self.folder), {})


if __name__ == "__main__":
    unittest.main()
