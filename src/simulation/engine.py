from src.simulation.generator import TrafficGenerator
from src.ai.traffic_ai import TrafficAI


class SimulationEngine:

    def __init__(self):

        self.generator = TrafficGenerator()

        self.ai = TrafficAI()

    def get_roads(self):

        roads = self.generator.generate()

        green = self.ai.decide_signal(roads)

        for road in roads:

            road.signal = "🔴 RED"

        green.signal = "🟢 GREEN"

        return roads