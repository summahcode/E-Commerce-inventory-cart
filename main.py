import re
#INVENTORY ON PHONE AND LAPTOP CHARGES
inventory = {
    "item1": {"name": "iphone chargers", "price": 4000, "stock": 35},
    "item2": {"name": "samsung chargers", "price":4500, "stock":42},
    "item3": {"name": "techno chargers", "price":2500, "stock":87},
    "item4": {"name": "Redmi chargers", "price":2500, "stock":64},
    "item5": {"name": "Google pixel chargers", "price":7500, "stock":36},
    "item6": {"name": "Nokia chargers", "price":5000, "stock":44},
    "item7": {"name": "Hp laptop chargers", "price":11500, "stock":98},
    "item8": {"name": "Dell laptop chargers", "price":8500, "stock":32},
    "item9": {"name": "MacBook chargers", "price":16500, "stock":25},
    "item10": {"name": "Lenovo laptop chargers", "price":9000, "stock":27},
}

coupons= {
    "SAVE10": 0.10,
    "SAVE20": 0.20
}

cart = {}
while True:
    print("\n===== INVENTORY=====")
    for item in inventory:
        print(item, "-", inventory[item], ["name"], ["price"],"-₦", inventory[item], ["price"], "-stock:", inventory[item], ["stock"])
        choice = input("\nadd / remove / checkout / exit : ").lower()
        if choice =="add":

            item = input("Please enter item ID: ")
            qty = int(input("Enter quantity: "))

            if item in inventory:
                if qty <= inventory[item] ["stock"]:
                    if item in cart:
                        cart[item] += qty
                    else:
                        cart[item] = qty
                    print("Item added to cart successfully")
                else:
                    print("Not enough stock")
            else:
                print("Iten not found")
        elif choice == "remove":
            item = input("Enter item ID: ")
            if item in cart:
                del cart[item]
                print("Item removed")
            else:
                print("Item in cart")
        elif choice == "checkout":

            while True:
                email = input(" Please enter your email address:  ")
                print(email)
                if not email =="contactsummah@gmail.com":
                    print("Invalid email!")
                    break
            
                total = 0
                for item in cart:
                    qty = cart[item]
                    total += inventory[item] ["price"] * qty
                    inventory[item]["stock"] -= qty

                print("\nTotal Amount: ₦", total)
                file = open("receipt.text", "w")

                file.write("E.COMMERCE RECEIPT\n")
                file.write("customer: " + email + "\n\n")
                for item in cart:
                    file.write(
                        inventory[item]["name"] + 
                        " X " +
                        str(cart[item]) +
                        "\n"
                    )
                file.write("\nTotal: ₦" + str(total))
                file.close()
                print("Receipt saved successfully")

        elif choice == "exit":
            break
        else:
            print("Invalid option")

                                            
            

            
