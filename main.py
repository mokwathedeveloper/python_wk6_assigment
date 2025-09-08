# main.py

# --- Assignment 1: Design Your Own Class ---

# Define a class named 'Smartphone'. A class is a blueprint for creating objects.
class Smartphone:
    """
    Represents a basic smartphone with a brand and model.
    """
    # This is the constructor method. It's called automatically when a new object is created.
    # It initializes the object's attributes (instance variables).
    def __init__(self, brand, model):
        """
        Initializes a new Smartphone object.
        Args:
            brand (str): The brand name of the smartphone.
            model (str): The model name of the smartphone.
        """
        self.brand = brand
        self.model = model

    # This is a method, a function that belongs to the class.
    # It can access the object's attributes using 'self'.
    def display_info(self):
        """
        Prints the smartphone's brand and model information.
        """
        print(f"Brand: {self.brand}, Model: {self.model}")


# This is inheritance. The 'SuperSmartphone' class inherits all attributes and methods
# from the 'Smartphone' class (the parent class).
class SuperSmartphone(Smartphone):
    """
    Represents a more advanced smartphone that inherits from Smartphone
    and adds a new feature. This demonstrates inheritance.
    """
    # We extend the constructor to include a new attribute specific to SuperSmartphone.
    def __init__(self, brand, model, has_folding_screen):
        """
        Initializes a new SuperSmartphone object.
        Args:
            brand (str): The brand name of the smartphone.
            model (str): The model name of the smartphone.
            has_folding_screen (bool): True if the phone has a folding screen, otherwise False.
        """
        # 'super().__init__()' calls the constructor of the parent class (Smartphone)
        # to handle the initialization of 'brand' and 'model'.
        super().__init__(brand, model)
        self.has_folding_screen = has_folding_screen

    # A new method that is only available in the SuperSmartphone class.
    def show_super_feature(self):
        """
        Displays the unique feature of the SuperSmartphone.
        """
        if self.has_folding_screen:
            print("This is a super smartphone! It has a folding screen.")


# --- Activity 2: Polymorphism Challenge ---

# Polymorphism allows objects of different classes to be treated as objects of a common super class.
# A common way to show this is when different classes share the same method name.

class Vehicle:
    """
    A base class for different types of vehicles.
    While not strictly required for this example, it's good practice
    to have a base class for polymorphism.
    """
    def move(self):
        """
        A placeholder move method that will be overridden by subclasses.
        """
        print("Vehicle is moving.")

class Car(Vehicle):
    """
    Represents a Car. It inherits from Vehicle and provides its own
    implementation of the move() method.
    """
    def move(self):
        """
        Overrides the parent method to define how a car moves.
        """
        print("Car is Driving on the road.")

class Plane(Vehicle):
    """
    Represents a Plane. It inherits from Vehicle and provides its own
    implementation of the move() method.
    """
    def move(self):
        """
        Overrides the parent method to define how a plane moves.
        """
        print("Plane is Flying in the sky.")


# --- Main execution block ---
# This part of the script will run when the file is executed.
if __name__ == "__main__":
    print("--- Smartphone Class Demo ---")
    # Create an object (instance) of the Smartphone class.
    my_phone = Smartphone("TechCorp", "Innovate X")
    my_phone.display_info()

    # Create an object of the SuperSmartphone subclass.
    my_super_phone = SuperSmartphone("TechCorp", "Foldable Pro", True)
    my_super_phone.show_super_feature()

    print("\n--- Polymorphism Demo ---")
    # Create instances of the Car and Plane classes.
    my_car = Car()
    my_plane = Plane()

    # The 'for' loop demonstrates polymorphism.
    # Even though 'vehicle' can be a Car or a Plane, we can call the .move()
    # method on it, and Python will execute the correct version of the method.
    for vehicle in [my_car, my_plane]:
        vehicle.move()
