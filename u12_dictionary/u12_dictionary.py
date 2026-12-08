#dictionaries
menu = {"spaghetti":15.95, "hamburger":7.90, "coke":4.50} #key can be string / integer (cannot float) , value can be anything

price_ham = menu["hamburger"]
print(price_ham)

#change value of key

menu["spaghetti"] = 25.95
print(menu)

#add a key/value pair into dictioary
menu["pizza"] = 45.88
print(menu)    #key must be unique and is case sensitive




menu["Spaghetti"] = 25.95
print(menu)



#delete key value pair from dictionary

del menu["hamburger"]
print(menu)


#loop thru dictionary


for food in menu :  
    # print(food)
    print(f"{food} : ${menu[food]}")             #variable only pulls out key


#check existence in dictionary

# choice = input("what do u want")
# if choice in menu:
#     print(f"{choice} costs $ {menu[choice]}")
# else:
#     print(f"sorry we do not sell {choice}")

#keep asking until customer say stop, keep a tally of what the customer order in total, show itemised receipt

orderlist = []


while True:
    order = input("What do you want to order?: ")
   
    if not order == "stop":
        print("order received")
        print(f"this costs {menu[order]}") # ??
        orderlist.append(order)
    elif order in menu:
        print("Item does not exist")
    else:
        print("Order finished")
        break

receiptlist = []
print("")
print("Receipt:")
for i in range(len(orderlist)):
    receiptlist.append(menu[orderlist[i]])   
    print(f"Item Number {i+1}: {orderlist[i]} which costs ${menu[orderlist[i]]}")

print(f"Total bill: ${sum(receiptlist)}")





