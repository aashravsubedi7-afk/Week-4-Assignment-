# items available in the shop

inventory = {
    "rice": {"price": 120, "stock": 20},
    "milk": {"price": 90, "stock": 10},
    "bread": {"price": 60, "stock": 15},
    "eggs": {"price": 15, "stock": 30}
}

# customer order

cart = {
    "rice": 2,
    "milk": 3,
    "eggs": 12
}

def process_order(inventory, cart):

    total_bill = 0

    print("---- Bill ----")

    # check each item in cart
    for item in cart:

        qty = cart[item]

        # check if enough stock is available
        if qty <= inventory[item]["stock"]:

            cost = inventory[item]["price"] * qty

            total_bill = total_bill + cost

            # reduce stock after purchase
            inventory[item]["stock"] = inventory[item]["stock"] - qty

            print(item, "x" + str(qty), "= NPR", cost)

        else:
            print("Sorry, not enough stock for", item)

    print("Grand Total: NPR", total_bill)

    print("------ Updated Stock ------")

    # show remaining stock
    for item in inventory:
        print(item, "=", inventory[item]["stock"])

process_order(inventory, cart)