to_do_list = []
add = input("Do you wanna add a task to the list? (Y/N)")


while add.lower() == "y" or add.lower() == "yes":
    to_do_list.append(input("Write your task here "))
    add = input("Do you wish do add nother task to the list? (Y/N)")
while add.lower() == "n" or add.lower() == "no":
    remove = input("do you wish to remove a task then? (Y/N)")
    if remove.lower() == "y":
        print(to_do_list)
        to_do_list.pop(
            int(input("write the number of the task you wish to remove (first is 0)")))
        print(to_do_list)
    elif remove.lower() == "n":
        print(f"your current tasks are {to_do_list}")
        add = input("do you wish to add a task to the list?")
