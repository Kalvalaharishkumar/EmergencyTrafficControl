import random

from src.simulation.road import Road


class TrafficGenerator:

    def generate(self):

        roads = []

        names = [
            "North Road",
            "East Road",
            "South Road",
            "West Road"
        ]

        emergency_created = False

        for name in names:

            road = Road(name)

            road.vehicle_count = random.randint(5, 40)

            if road.vehicle_count <= 10:

                road.congestion = "Low"
                road.green_time = 10

            elif road.vehicle_count <= 20:

                road.congestion = "Medium"
                road.green_time = 15

            elif road.vehicle_count <= 30:

                road.congestion = "High"
                road.green_time = 20

            else:

                road.congestion = "Very High"
                road.green_time = 25

            road.remaining_time = road.green_time

            if not emergency_created and random.randint(1, 100) <= 20:

                road.emergency = True

                road.emergency_type = random.choice([
                    "🚑 Ambulance",
                    "🚒 Fire Engine",
                    "🚓 Police"
                ])

                emergency_created = True

            roads.append(road)

        return roads