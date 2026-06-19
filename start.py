products = {
    "item1": {"name": "iphone chargers", "price": 4000},
    "item2": {"name": "samsung chargers", "price":4500},
    "item3": {"name": "techno chargers", "price":2500},
    "item4": {"name": "Redmi chargers", "price":2500},
    "item5": {"name": "Google pixel chargers", "price":7500},
    "item6": {"name": "Nokia chargers", "price":5000},
    "item7": {"name": "Hp laptop chargers", "price":11500},
    "item8": {"name": "Dell laptop chargers", "price":8500},
    "item9": {"name": "MacBook chargers", "price":16500},
    "item10": {"name": "Lenovo laptop chargers", "price":9000},

}
print("PRICES FOR ALL PRODUCT")
for items in products :
    print(items, "-", products[items]["name"], "-₦", products[items]["price"])
product_id = input("\nEnter product ID : ")
if product_id in products:
    budget_price = int(input("Enter your budget price: "))
    current_price = products[product_id]["price"]
    print("\nproduct:", products[product_id]["name"])
    print("curent price: ₦", current_price)
    print("budget price: ₦", budget_price)    
    if current_price <=  budget_price:
        print("\nALERT")
        print("price has reached your budget.")
        status = "ALERT"

    else:
        print("\n price is still above your budget.")
        status = "ABOVE BUDGET"
    file = open("price_history.txt", "a")
    file.write(
        products[product_id]["name"]
        + " | ₦"
        + str(current_price)
        + " | "
        + status
        + "\n"
    ) 
    file.close()
    print("Price history saved.")
else:
    print("Product Not Found.")       