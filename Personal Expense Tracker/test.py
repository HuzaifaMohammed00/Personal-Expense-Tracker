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
        print(sortlist)
        print([sortlist[0]])
        for val, key in [sortlist[0]]:
            print("The Big price for|", key + " |", "And =", val + "$")


big_price()
