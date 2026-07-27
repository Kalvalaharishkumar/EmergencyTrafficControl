class Road:

    def __init__(self, name):

        self.name = name

        self.vehicle_count = 0

        self.signal = "🔴 RED"

        self.congestion = "Low"

        self.green_time = 10

        self.remaining_time = 10

        self.waiting_time = 0

        self.emergency = False

        self.emergency_type = None

        # New AI Score
        self.priority_score = 0.0