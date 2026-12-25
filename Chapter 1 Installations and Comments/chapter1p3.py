#Q3. Write a Python program to list all files in a directory.
#Answer:
import os

directory_path = input("Enter the directory path: ")

contents = os.listdir(directory_path)
print(contents)