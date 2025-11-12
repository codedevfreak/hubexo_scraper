# tests/conftest.py
import os
import sys

# tambahkan parent folder project ke sys.path agar 'src' bisa di-import
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
