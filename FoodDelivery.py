class User:
    def __init__(self, name, location):
        self.name = name
        self.location = location
    def login(self):
        print(f"{self.name} logged in from {self.location}")
class Customer(User):
    def __init__(self, name, location, order_item):
        super().__init__(name, location)
        self.order_item = order_item
    def place_order(self):
        print(f"{self.name} ordered {self.order_item}")
class DeliveryPartner(User):
    def __init__(self, name, location, vehicle_type):
        super().__init__(name, location)
        self.vehicle_type = vehicle_type
    def deliver_order(self):
        print(f"{self.name} is delivering using {self.vehicle_type}")
customer1 = Customer("Maharshi", "Hyderabad", "Pizza")
partner1 = DeliveryPartner("Ravi", "Hyderabad", "Bike")
print("----- Customer Actions -----")
customer1.login()
customer1.place_order()
print("----- Delivery Partner Actions -----")
partner1.login()
partner1.deliver_order()