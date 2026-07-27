class TrafficPredictor:

    def predict(self, vehicle_count):

        if vehicle_count <= 15:
            return "🟢 LOW"

        elif vehicle_count <= 30:
            return "🟡 MEDIUM"

        else:
            return "🔴 HIGH"