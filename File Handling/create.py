file_name = input('Enter your file name: ')
file = open(file_name, "x")
writing_text = input(f'What do you want to write in {file_name}: ')
file.write(writing_text)
file.close()

# file_name = input('Enter your file name: ')

# try:
#     file = open(file_name, "x")  # "x" mode means create, fail if exists
# except FileExistsError:
#     print(f"Error: File '{file_name}' already exists.")
# except Exception as e:
#     print(f"Error: {e}")
# else:
#     writing_text = input(f'What do you want to write in {file_name}: ')
#     file.write(writing_text)
#     file.close()
#     print(f"File '{file_name}' created and text written successfully.")
