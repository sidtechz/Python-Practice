spam_comment = ["make alot of money", "buy now", "subscribe this", "click this"]

comment = input("Enter your comment: ")

if comment.lower() in spam_comment:
    print("comment is spam")
else:
    print("comment is not spam")