from functions.run_python_file import run_python_file

def main():

    print(f'\n--------------- test #1 -----------------------------')
    #print(f'Result for run_python_file("calculator", "main.py")')
    result = run_python_file("calculator", "main.py")
    print(f'{result}')

    print(f'\n-------------- test #2 ------------------------------')
    #print(f'Result for run_python_file("calculator", "main.py", ["3 + 5"])')
    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print(f'{result}')

    print(f'\n--------------- test #3 -----------------------------')
    #print(f'Result for run_python_file("calculator", "tests.py"))')
    result = run_python_file("calculator", "tests.py")
    print(f'{result}')

    print(f'\n--------------- test #4 -----------------------------')
    #print(f'Result for run_python_file("calculator", "../main.py")')
    result = run_python_file("calculator", "../main.py")
    print(f'{result}')

    print(f'\n--------------- test #5 -----------------------------')
    #print(f'Result for run_python_file("calculator", "nonexistent.py")')
    result = run_python_file("calculator", "nonexistent.py")
    print(f'{result}')

    print(f'\n--------------- test #6 -----------------------------')
    #print(f'Result for run_python_file("calculator", "lorem.txt")')
    result = run_python_file("calculator", "lorem.txt")
    print(f'{result}')

if __name__ == "__main__":
    main()