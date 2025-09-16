class CourierApp:
    def __init__(self): 
        self.orders = []

    # Add order 
    def add_order(self, n, a, c):
        self.orders.append({
            "name": n,
            "address": a,
            "charge": c,
            "status": "Pending"
        })

    # View order
    def view_orders(self):
        if not self.orders:
            print("No order!")
            return
        for i, o in enumerate(self.orders, 1):
            print(f"{i}. {o['name']} -> {o['address']}")
            print(f"   ${o['charge']} | {o['status']}")

    # Update Status
    def update_status(self, i):
        if 0 < i <= len(self.orders):
            self.orders[i-1]["status"] = "Delivered"  
            print(f"Order {i} marked as Delivered.")
        else:
            print("Invalid order number!")

    # Remove order
    def remove_order(self, i):
        if 0 < i <= len(self.orders):
            r = self.orders.pop(i-1)
            print(f"Removed {r['name']}")
        else:
            print("Invalid order number!")

    # Show Total earnings
    def total_earning(self):
        total = sum(o["charge"] for o in self.orders)  
        print(f"Total Earning: ${total}")

    # Run Menu
    def run(self):
        while True:
            print("\n1. Add  2. View  3. Update Status  4. Remove  5. Earnings  6. Exit")
            c = input("Choice: ")
            if c == "1":
                n = input("Name: ")
                a = input("Address: ")
                ch = float(input("Charges $: "))
                self.add_order(n, a, ch)
            elif c == "2":
                self.view_orders()
            elif c == "3":
                self.view_orders()
                try:
                    self.update_status(int(input("Order #: ")))
                except ValueError:
                    print("Invalid input! Enter a number.")
            elif c == "4":
                self.view_orders()
                try:
                    self.remove_order(int(input("Order #: ")))  
                except ValueError:
                    print("Invalid input! Enter a number.")
            elif c == "5":
                self.total_earning()
            elif c == "6":
                print("Exiting Courier App. Goodbye!")
                break
            else:
                print("Invalid Choice!")

# Run the App
CourierApp().run()
