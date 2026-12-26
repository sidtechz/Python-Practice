
sub1 = int(input("Enter marks of sub 1: "))

sub2 = int(input("Enter marks of sub 2: "))

sub3 = int(input("Enter marks of sub 3: "))

total_percentage = ((sub1 + sub2 + sub3)/300) * 100

if total_percentage >= 40 and sub1 >= 33 and sub2 >= 33 and sub3 >= 33:
    print("You are pass:", total_percentage , "\n", "Marks of sub 1:", sub1 , "\n", "Marks of sub 2:", sub2 , "\n", "Marks of sub 3:", sub3)
else:
    print("You are failed, try again next time")