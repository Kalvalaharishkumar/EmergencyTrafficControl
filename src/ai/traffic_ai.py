class TrafficAI:

    def calculate_priority(self, road):

        # Vehicle Score
        vehicle_score = road.vehicle_count * 0.5

        # Congestion Score
        congestion_weight = {
            "Low": 10,
            "Medium": 20,
            "High": 30,
            "Very High": 40
        }

        congestion_score = congestion_weight.get(
            road.congestion,
            10
        )

        # Emergency Score
        emergency_score = 50 if road.emergency else 0

        # Final Priority Score
        road.priority_score = (
            vehicle_score +
            congestion_score +
            emergency_score
        )

        return road.priority_score

    def decide_signal(self, roads):

        # Calculate score for every road
        for road in roads:
            self.calculate_priority(road)

        # Select road with highest score
        return max(
            roads,
            key=lambda road: road.priority_score
        )