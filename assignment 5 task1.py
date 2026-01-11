dict1={'ankit':130,'batra':135,'goli':140}
user=input("Enter the student's name: ")
if user in dict1:
    print(f"{user}'s Marks:{dict1[user]}")
else:
    print("student not found")

