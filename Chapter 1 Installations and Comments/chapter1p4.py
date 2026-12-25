#Q4.Add comments in the code of previous question to explain the code.
#Answer:
# List files in a directory
import os

#Describe the directory path to list files
directory_path = input("Enter the directory path: ")

#Listing the contents of the directory
contents = os.listdir(directory_path)

#To print the contents of the directory
print(contents)
