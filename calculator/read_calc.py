import os

files = [
    "calculator/main.py",
    "calculator/pkg/calculator.py",
    "calculator/pkg/render.py",
    "calculator/README.md",
]

for f in files:
    print("=" * 60)
    print("FILE:", f)
    print("=" * 60)
    try:
        with open(f, "r") as fh:
            print(fh.read())
    except Exception as e:
        print("ERROR:", e)
