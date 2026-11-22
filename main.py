def add_info(date, type, price):
    """
    this method for adding the information from user and add it to the file
    """
    with open("PET.txt", "r") as file:
        lines = file.readlines()
    new_id = len(lines) + 1
    with open("PET.txt", "a") as file:
        file.write(f"{new_id},{date},{type},{price}\n")


def display_info():
    with open("PET.txt") as file:
        for lines in file:
            id, date, type, price = lines.strip().split(",")
            print(f"ID:{id}| Date:{date} | Type:{type} | Price:{price}")
            print("-" * 40)


def total_price():
    count = 0
    with open("PET.txt") as file:
        for lines in file:
            id, date, type, price = lines.strip().split(",")
            count += int(price)
    print("The Total Price: ", count)


def big_price():
    dic = {}
    lst = list()
    with open("PET.txt") as file:
        for lines in file:
            words = lines.strip().split(",")
            dic[words[2]] = words[3]
        for key, val in dic.items():
            lst.append((key, val))
        sortlist = sorted(lst, reverse=True)
        for val, key in [sortlist[0]]:
            print("The Big price for |", key + " |", "And =", val + "$")


def search_by_type(type):
    with open("PET.txt") as file:
        for lines in file:
            id, date, type_, price = lines.strip().split()
            if type_ == type:
                print(lines)


def big_type():
    type_ = {}

    big_amount = None
    big_type_name = None
    with open("PET.txt") as file:
        for lines in file:
            lines = lines.split(",")
            type_[lines[1]] = type_.get(lines[2], 0) + int(lines[3])
        for key, val in type_.items():
            if big_amount is None or val > big_amount:
                big_amount = val
                big_type_name = key
    return big_type_name, big_amount


def delete_expense(id):
    display_info()
    lis = []
    with open("PET.txt", "r") as file:
        lines = file.readlines()
        for ind, line in enumerate(lines, start=1):
            if ind != id:
                lis.append(line)
        with open("PET.txt", "w") as file:
            file.write(line)


while True:
    user_chice = int(input("""
    1. Add information
    2. Display information
    3. Get the Total price
    4. Get the Big price
    5. search by type
    6. big type
    7. delete expense
    8. break
        
    """))
    if user_chice == 1:
        print("pleas inter the date ")
        day = input("Day: ")
        month = input("month: ")
        year = input("year: ")
        date = f"{day}-{month}-{year}"
        type = input("pleas inter the type ")
        price = input("pleas inter the price ")
        add_info(date, type, price)
        print("done")
    elif user_chice == 2:
        display_info()
    elif user_chice == 3:
        total_price()
    elif user_chice == 4:
        big_price()
        # print(big_price())
    elif user_chice == 5:
        type = input("enter the type that you want search: ")
        search_by_type(type)
    elif user_chice == 6:
        print(big_type())
    elif user_chice == 7:
        display_info()
        user_input = int(input("enter the id of the expense: "))
        delete_expense(user_input)
    elif user_chice == 8:
        break
    else:
        print("invalid chice: ")
