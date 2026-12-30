#!/usr/bin/env python3
"""Compatibility wrapper. Prefer company.py.

    python3 store.py <site-url> <output-folder>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from company import *  # noqa: F401,F403
from company import main

if __name__ == '__main__':
    main()
