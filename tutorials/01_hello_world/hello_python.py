#!/usr/bin/env python3
"""Tutorial 1: Minimal Python 'Hello, World!' environment check."""
import sys


def main():
    print("Hello, World!")
    print(f"Python version: {sys.version.split()[0]}")


if __name__ == "__main__":
    main()
