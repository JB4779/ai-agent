from functions.get_file_content import get_file_content

def main():

    print(f'\n--------------------------------------------')
    result = get_file_content("calculator", "lorem.txt")
    print(f'lorem.txt length: {len(result)}')
    print(f'lorem.txt truncated: {"truncated" in result}')

    print(f'\n--------------------------------------------')
    print(f'Result for get_file_content("calculator", "main.py")')
    result = get_file_content("calculator", "main.py")
    print(f'{result}')

    print(f'\n--------------------------------------------')
    print(f'Result for get_file_content("calculator", "pkg/calculator.py")')
    result = get_file_content("calculator", "pkg/calculator.py")
    print(f'{result}')

    print(f'\n--------------------------------------------')
    print(f'Result for get_file_content("calculator", "/bin/cat")')
    result = get_file_content("calculator", "/bin/cat")
    print(f'{result}')

    print(f'\n--------------------------------------------')
    print(f'Result for get_file_content("calculator", "pkg/does_not_exist.py")')
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print(f'{result}')


if __name__ == "__main__":
    main()