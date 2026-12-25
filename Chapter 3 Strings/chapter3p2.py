#Q.2 Write a Python program to fill in a letter template given below with name and date.
'''letter =
Dear <|Name|>,
You are selected!
<|Date|>
'''
#Answer:
name = input("Enter the name: ")
date = input("Enter the Date: ")
letter = '''
Dear <|Name|>,
You are selected!
<|Date|>
'''

print(letter.replace("<|Name|>", name).replace("<|Date|>", date))
