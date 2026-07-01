class vehicle:
    def __init__(self, vehicle_id, brand, speed, rent_per_day):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.speed = speed
        self.rent_per_day = rent_per_day
        self.available = True   


    def display(self):
        print(f"Vehicle ID: {self.vehicle_id}")
        print(f"Brand: {self.brand}")
        print(f"Speed: {self.speed} km/h")
        print(f"Rent per day: ${self.rent_per_day}")
        print(f"Available: {'Yes' if self.available else 'No'}")

class bike(vehicle):
    def __init__(self, vehicle_id, brand, speed, rent_per_day, cc):
        super().__init__(vehicle_id, brand, speed, rent_per_day)
        self.cc = cc
        self.available = True

    def display(self):
        super().display()
        print(f"Engine Capacity: {self.cc} cc")

class car(vehicle):
    def __init__(self, vehicle_id, brand, speed, rent_per_day, seats):
        super().__init__(vehicle_id, brand, speed, rent_per_day)
        self.seats = seats

    def display(self):
        super().display()
        print(f"Number of Seats: {self.seats}")

class customer:        
    def __init__(self, customer_id, name, age):
        self.customer_id = customer_id
        self.name = name
        self.age = age

    def display(self):
        print(f"Customer ID: {self.customer_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

class RentalSystem:
    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    def show_available(self):
        for vehicle in self.vehicles:
            if vehicle.available:
                vehicle.display()
                print("-" * 20)

    def rent_vehicle(self, vehicle_id):
        for vehicle in self.vehicles:
            if vehicle.vehicle_id == vehicle_id and vehicle.available:
                vehicle.available = False
                print(f"{customer_name} rented {vehicle.brand}")
                return
        print("Vehicle not available")

    def return_vehicle(self, vehicle_id, days):
        for vehicle in self.vehicles:
            if vehicle.vehicle_id == vehicle_id:
                vehicle.available = True
                amount = vehicle.rent_per_day * days
                print("Vehicle returned")
                print("Total Amount:", amount)
                return
        print("Vehicle not found")

Rental_system= RentalSystem()
bike1 = bike("B001", "Yamaha", 120, 15, 150)
car1 = car("C001", "Toyota", 180, 50, 5)
bike2 = bike("B002", "Honda", 110, 12, 125)
car2 = car("C002", "Ford", 200, 60, 4)
bike3 = bike("B003", "Suzuki", 130, 18, 200)
car3 = car("C003", "BMW", 220, 80, 5)
Rental_system.add_vehicle(bike1)
Rental_system.add_vehicle(car1) 
Rental_system.add_vehicle(bike2)
Rental_system.add_vehicle(car2)
Rental_system.add_vehicle(bike3)
Rental_system.add_vehicle(car3)

while True:
    print("\n1. Show Available Vehicles")
    print("2. Rent a Vehicle")
    print("3. Return a Vehicle")
    print("4. Exit")
    choice = input("Enter your choice: ")

    if choice == '1':
        Rental_system.show_available()

    elif choice == '2':
        vehicle_id = input("Enter Vehicle ID to rent: ")
        customer_name = input("Enter Customer Name: ")
        Rental_system.rent_vehicle(vehicle_id)
        print(f"Vehicle rented : {vehicle_id}, {customer_name}")

    elif choice == '3':
        vehicle_id = input("Enter Vehicle ID to return: ")
        days = int(input("Enter number of days rented: "))
        Rental_system.return_vehicle(vehicle_id, days)

    elif choice == '4':
        break
    else:
        print("Invalid choice. Please try again.")
        
