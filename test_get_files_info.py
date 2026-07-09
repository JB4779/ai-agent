from functions.get_files_info import get_files_info

def main():

    print(f'\n--------------------------------------------')
    print(f'Result for current directory:')
    result = get_files_info("calculator", ".")
    print(f'{result}')
   
    print(f'\n--------------------------------------------')
    print(f"Result for 'pkg' directory:")
    result = get_files_info("calculator", "pkg")
    print(f'{result}')
     
    print(f'\n--------------------------------------------')
    print(f"Result for '/bin' directory:")
    result = get_files_info("calculator", "/bin")
    print(f'{result}')
  
    print(f'\n--------------------------------------------')
    print(f"Result for '../' directory:")
    result = get_files_info("calculator", "../")
    print(f'{result}')
  

  

if __name__ == "__main__":
    main()

