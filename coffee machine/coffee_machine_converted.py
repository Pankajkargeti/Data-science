from abc import ABC, abstractmethod

# Abstract Coffee Class
class Coffee(ABC):

    def __init__(self, name, price):
        self.__name = name
        self.__price = price

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def show_bill(self):
        print(f"\nTotal Price: ₹{self.__price}")

    @abstractmethod
    def recipe(self):
        pass

    def coffee_art(self):
        print(r"""
           ( (
            ) )
         ........_
         |      |_|
         \      /
          `----'
        """)

# Latte Class
class Latte(Coffee):

    def __init__(self):
        super().__init__("Latte", 180)

    def recipe(self):
        print("\nPreparing Latte...")
        print("Adding Espresso")
        print("Adding Milk")
        print("Adding Foam")

# Americano Class
class Americano(Coffee):

    def __init__(self):
        super().__init__("Americano", 150)

    def recipe(self):
        print("\nPreparing Americano...")
        print("Adding Espresso")
        print("Adding Hot Water")

# Matcha Class
class Matcha(Coffee):

    def __init__(self):
        super().__init__("Matcha", 200)

    def recipe(self):
        print("\nPreparing Matcha...")
        print("Adding Matcha Powder")
        print("Adding Milk")
        print("Adding Sugar")

# Coffee Machine Class
class CoffeeMachine:

    def serve(self, coffee):
        print("\n========================")
        print(f"Serving {coffee.get_name()}")
        print("========================")

        coffee.coffee_art()
        coffee.recipe()
        coffee.show_bill()

        print("\nCoffee Ready ☕")

# Main Function
def main():

    machine = CoffeeMachine()

    while True:
        print("\n====== COFFEE MENU ======")
        print("1. Latte")
        print("2. Americano")
        print("3. Matcha")
        print("4. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            coffee = Latte()

        elif choice == "2":
            coffee = Americano()

        elif choice == "3":
            coffee = Matcha()

        elif choice == "4":
            print("\nThank You!")
            break

        else:
            print("\nInvalid Choice")
            continue

        machine.serve(coffee)

if __name__ == "__main__":
    main()
