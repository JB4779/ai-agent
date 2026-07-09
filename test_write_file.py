from functions.write_file import write_file

def main():

    print(f'\n--------------------------------------------')
    print(f'Result for write_file("calculator", "lorem.txt", "wait, this isn\'t lorem ipsum"')
    result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(f'{result}')

    print(f'\n--------------------------------------------')
    print(f'Result for write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"')
    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(f'{result}')

    print(f'\n--------------------------------------------')
    print(f'Result for write_file("calculator", "/tmp/temp.txt", "this should not be allowed")')
    result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(f'{result}')

   

if __name__ == "__main__":
    main()