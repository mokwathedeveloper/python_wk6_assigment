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
