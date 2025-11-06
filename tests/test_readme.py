import unittest
import doctest
import pathlib

def test_readme_examples():
    doctest.testfile(str(pathlib.Path(__file__).parent.parent / "README.md"), optionflags=doctest.ELLIPSIS)

if __name__ == "__main__":
    unittest.main()