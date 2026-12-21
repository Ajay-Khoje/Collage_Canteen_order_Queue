
orders = []

print("===== College Canteen Order Queue =====")

while True:     

    print("\n1. Add Orders")
    print("2. Complete Orders")
    print("3. Display Remaining Orders")
    print("4. Exit")

    choice = int(input("\nEnter your Choice: "))

    if choice == 1:

        count = int(input("How many orders do you want to add? :"))
        if count <=0:
            print("---Please Enter A Valid Number Of Orders!---")
            continue

        for i in range(1, count + 1):

            order = input(f"Enter Order {i}: ")

            if order.strip():
                orders.append(order)
                print("Order Added Successfully!")
            else:
                print("Empty Order Not Allowed!")

    elif choice == 2:

        if orders:

            completed_order = orders.pop(0)

            print("Completed Order:", completed_order)

        else:
            print("No Orders Available!")

    elif choice == 3:

        if orders:

            print("\nRemaining Orders:")

            for i, order in enumerate(orders, start=1):
                print(f"{i}. {order}")

        else:
            print("No Remaining Orders!")

    elif choice == 4:

        print("Exiting Canteen Order Queue...")

        break

    else:
        print("Invalid Choice! Please Try Again.")
