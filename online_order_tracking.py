import random
from datetime import datetime

class Order:
    def __init__(self, customer_name, items):
        self.order_id = random.randint(1000, 9999)
        self.customer_name = customer_name
        self.items = items
        self.status = "Order Placed"
        self.order_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.total_amount = sum(item["price"] * item["quantity"] for item in items)

    def display_order(self):
        print("\n==============================")
        print("        ORDER DETAILS")
        print("==============================")
        print(f"Order ID      : {self.order_id}")
        print(f"Customer Name : {self.customer_name}")
        print(f"Order Time    : {self.order_time}")
        print(f"Status        : {self.status}")
        print("\nItems Ordered:")
        for item in self.items:
            print(f"{item['name']} - ₹{item['price']} x {item['quantity']}")
        print(f"\nTotal Amount: ₹{self.total_amount}")
        print("==============================")

class OrderSystem:
    def __init__(self):
        self.orders = {}

    def place_order(self):
        print("\n----- Place New Order -----")
        customer = input("Enter Customer Name: ")

        items = []

        while True:
            item_name = input("Item Name: ")
            price = float(input("Price: "))
            quantity = int(input("Quantity: "))

            items.append({
                "name": item_name,
                "price": price,
                "quantity": quantity
            })

            choice = input("Add another item? (yes/no): ").lower()
            if choice != "yes":
                break

        order = Order(customer, items)
        self.orders[order.order_id] = order

        print("\nOrder Placed Successfully!")
        print("Your Order ID is:", order.order_id)

    def track_order(self):
        order_id = int(input("Enter Order ID: "))

        if order_id in self.orders:
            self.orders[order_id].display_order()
        else:
            print("Order Not Found!")

    def update_status(self):
        order_id = int(input("Enter Order ID: "))

        if order_id in self.orders:
            print("\n1. Order Confirmed")
            print("2. Packed")
            print("3. Shipped")
            print("4. Out for Delivery")
            print("5. Delivered")

            choice = input("Select Status: ")

            status_list = {
                "1": "Order Confirmed",
                "2": "Packed",
                "3": "Shipped",
                "4": "Out for Delivery",
                "5": "Delivered"
            }

            if choice in status_list:
                self.orders[order_id].status = status_list[choice]
                print("Status Updated Successfully!")
            else:
                print("Invalid Choice")
        else:
            print("Order Not Found!")

    def view_all_orders(self):
        if not self.orders:
            print("No Orders Available.")
            return

        print("\n========= ALL ORDERS =========")
        for order in self.orders.values():
            order.display_order()

    def delete_order(self):
        order_id = int(input("Enter Order ID to Delete: "))

        if order_id in self.orders:
            del self.orders[order_id]
            print("Order Deleted Successfully!")
        else:
            print("Order Not Found!")

def main():
    system = OrderSystem()

    while True:
        print("\n===================================")
        print(" ONLINE ORDER PROCESSING SYSTEM")
        print("===================================")
        print("1. Place Order")
        print("2. Track Order")
        print("3. Update Order Status")
        print("4. View All Orders")
        print("5. Delete Order")
        print("6. Exit")

        choice = input("Enter your Choice: ")

        if choice == "1":
            system.place_order()

        elif choice == "2":
            system.track_order()

        elif choice == "3":
            system.update_status()

        elif choice == "4":
            system.view_all_orders()

        elif choice == "5":
            system.delete_order()

        elif choice == "6":
            print("Thank You for Using the Online Order Processing System!")
            break

        else:
            print("Invalid Choice! Please Try Again.")

if __name__ == "__main__":
    main()
