from datetime import date

#Request the name and prints on console
name = input("Please enter your name: ")
print(name)


#Check length of string with len() function
print(f"The number of letters for the name {name} is {len(name)}")

# Request the month in number format
b_month = int(input("What is your birthday month (1-12)? "))

#If month is the same as the current month, shows a message telling that your birthday
#is on the current month!
if(date.today().month == b_month):
    print("Your birthday is in this month!")
else:
    print("Boooooo")