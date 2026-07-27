import random


class Vehicle:

    def __init__(self):

        types = [
            "Car",
            "Bus",
            "Truck",
            "Bike",
            "Ambulance",
            "Fire Engine",
            "Police"
        ]

        self.type = random.choice(types)

        if self.type in ["Ambulance", "Fire Engine", "Police"]:
            self.priority = True
        else:
            self.priority = False