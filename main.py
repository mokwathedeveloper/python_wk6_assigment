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
