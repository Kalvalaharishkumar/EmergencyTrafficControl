class SignalController:

    def decide_signal(self, road):

        # Emergency vehicle gets highest priority
        if road.emergency:
            return "🟢 GREEN"

        # Traffic-based decision
        if road.vehicle_count > 30:
            return "🟢 GREEN"

        elif road.vehicle_count >= 15:
            return "🟡 YELLOW"

        else:
            return "🔴 RED"