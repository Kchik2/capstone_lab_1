#request number of classes
num_classes = int(input("How many classes are you taking?"))

#Init class list
class_names = []

#Loop that request the class names based on the amount of classes taken
for i in range(0,num_classes):
    name = input("Please type the name of the class: ")
    #Saves into list
    class_names.append(name)
#Print the list
for class_name in class_names:
    print(class_name)