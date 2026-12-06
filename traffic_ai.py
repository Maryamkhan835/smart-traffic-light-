import random
import matplotlib.pyplot as plt


# 1. Lane Class: Represents each road direction and its traffic state
class Lane:
    def __init__(self, direction, vehicle_count=0, has_emergency=False):
        self.direction = direction
        self.vehicle_count = vehicle_count
        self.has_emergency = has_emergency
        self.wait_time = 0

    def add_vehicles(self, count):
        self.vehicle_count += count

    def clear_vehicles(self, passed):
        self.vehicle_count = max(0, self.vehicle_count - passed)
        self.has_emergency = False
        self.wait_time = 0

    def increment_wait(self, seconds):
        if self.vehicle_count > 0:
            self.wait_time += seconds

    def priority_score(self):
        # Emergency vehicle receives highest priority (1000 bonus points)
        emergency_bonus = 1000 if self.has_emergency else 0
        # AI Priority Formula combining vehicle count and waiting time
        return emergency_bonus + (self.vehicle_count * 2) + (self.wait_time * 0.5)


# 2. TrafficLight Class: Controls signal state and green duration for each lane
class TrafficLight:
    def __init__(self, direction):
        self.direction = direction
        self.state = "RED"
        self.green_duration = 0

    def set_green(self, duration):
        self.state = "GREEN"
        self.green_duration = duration

    def set_red(self):
        self.state = "RED"
        self.green_duration = 0


# 3. SignalDecisionAgent Class: AI agent deciding optimal lane and green duration
class SignalDecisionAgent:
    def select_next_lane(self, lanes):
        return max(lanes, key=lambda lane: lane.priority_score())

    def compute_green_time(self, lane):
        if lane.vehicle_count == 0:
            return 10
        calculated_time = 10 + (lane.vehicle_count * 1)
        return min(40, calculated_time)


# 4. IntersectionSimulation Class: Manages the 4-way intersection simulation
class IntersectionSimulation:
    def __init__(self):
        self.directions = ["North", "South", "East", "West"]
        self.lanes = {d: Lane(d, random.randint(2, 12)) for d in self.directions}
        self.lights = {d: TrafficLight(d) for d in self.directions}
        self.agent = SignalDecisionAgent()

    def display_status(self, cycle, active_dir, green_time):
        print(f"\n==================== CYCLE {cycle} ====================")
        for d in self.directions:
            lane = self.lanes[d]
            light = self.lights[d]
            emerg = " [AMBULANCE!]" if lane.has_emergency else ""
            timer_info = f" ({green_time}s)" if light.state == "GREEN" else ""
            print(
                f"{d:<6} | Light: {light.state:<5}{timer_info:<6} | "
                f"Cars: {lane.vehicle_count:<2} | Wait: {lane.wait_time:<3}s | "
                f"Score: {lane.priority_score():.1f}{emerg}"
            )
        print(f"--> AI Decision: '{active_dir}' assigned GREEN for {green_time} seconds.")

    def plot_cycle_chart(self, cycle, active_dir):
        directions = self.directions
        cars = [self.lanes[d].vehicle_count for d in directions]
        waits = [self.lanes[d].wait_time for d in directions]

        x = range(len(directions))
        width = 0.35

        fig, ax = plt.subplots(figsize=(7, 4))
        ax.bar([i - width / 2 for i in x], cars, width, label="Vehicles (Cars)", color="#2b5c8f")
        ax.bar([i + width / 2 for i in x], waits, width, label="Wait Time (sec)", color="#e07a5f")

        labels = [f"{d}\n[GREEN]" if d == active_dir else d for d in directions]
        ax.set_xticks(list(x))
        ax.set_xticklabels(labels)
        ax.set_ylabel("Count / Seconds")
        ax.set_title(f"Cycle {cycle} - Lane Traffic & Wait Time (Active: {active_dir})")
        ax.legend()
        ax.grid(axis="y", linestyle="--", alpha=0.4)

        plt.tight_layout()
        plt.show()

    def run_cycle(self, cycle_num, show_chart=True):
        for light in self.lights.values():
            light.set_red()

        chosen_lane = self.agent.select_next_lane(list(self.lanes.values()))
        green_time = self.agent.compute_green_time(chosen_lane)
        self.lights[chosen_lane.direction].set_green(green_time)

        self.display_status(cycle_num, chosen_lane.direction, green_time)

        if show_chart:
            self.plot_cycle_chart(cycle_num, chosen_lane.direction)

        cars_passed = max(1, green_time // 2)
        chosen_lane.clear_vehicles(cars_passed)

        for d, lane in self.lanes.items():
            if d != chosen_lane.direction:
                lane.increment_wait(green_time)
                lane.add_vehicles(random.randint(1, 5))


if __name__ == "__main__":
    print("=================================================================")
    print("     SMART TRAFFIC LIGHT CONTROLLER USING AI LOGIC (OOP)         ")
    print("  Submitted by: Maryam Hafeez (F24-0915) & Muhammad Salman (F24-0471)")
    print("  Program: B.Sc. Artificial Intelligence - Semester 5 (Section C)")
    print("=================================================================")

    sim = IntersectionSimulation()

    # Run 2 automatic cycles with visual charts
    for cycle in range(1, 3):
        sim.run_cycle(cycle, show_chart=True)

    # Interactive live demo for presentation
    print("\n--- LIVE INTERACTIVE TEST ---")
    choice = input("Add emergency vehicle or extra cars to any lane? (y/n): ").strip().lower()
    if choice == "y":
        lane_name = input("Enter lane name (North/South/East/West): ").strip().capitalize()
        if lane_name in sim.lanes:
            try:
                extra_cars = int(input("Number of extra cars to add: "))
                emerg = input("Is there an ambulance/emergency vehicle? (y/n): ").strip().lower() == "y"
                sim.lanes[lane_name].add_vehicles(extra_cars)
                sim.lanes[lane_name].has_emergency = emerg
                sim.run_cycle(3, show_chart=True)
            except ValueError:
                print("Please enter a valid number for cars.")
        else:
            print("Invalid lane name! Please choose North, South, East, or West.")
