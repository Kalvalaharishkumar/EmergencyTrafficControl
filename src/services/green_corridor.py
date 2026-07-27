class GreenCorridor:

    def create_corridor(self, roads):

        for road in roads:

            if road.emergency:

                road.signal = "🟢 GREEN"

                road.waiting_time = 0

            else:

                if road.vehicle_count > 30:
                    road.signal = "🟡 YELLOW"
                    road.waiting_time = 10

                else:
                    road.signal = "🔴 RED"
                    road.waiting_time = 20

        return roads