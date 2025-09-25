

Item_to_List = input("Please enter an item to list: ")
Minimum = float(input("Pleae enter the minimm for this item: " ))
Bid = "y"
while Bid == "y":
    print("Available items is: ", Item_to_List)
    
    Bid = input("Would you like to bid on the available item? ")
    Bid = Bid.lower()
    if Bid != "y":
        break
    Bid_Amt = float(input("Please enter a bid amount:"))
    if Bid_Amt >= Minimum:
        print(f"Congratulations, you win the {Item_to_List}.  You must pay within 24 hours")
        Bid = "n"
    else:
        print("Your bid did not meet the required minimum")
        
        