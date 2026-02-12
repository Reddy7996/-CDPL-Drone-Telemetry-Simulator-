"""
CDPL Chakravyuha Dynamics - Drone Telemetry Simulator
Author: V. Sri Ram Reddy
Role: CSWE Intern (Software)
Date: February 2026

This program simulates real-time drone telemetry data for 30 seconds,
displaying altitude, speed, battery percentage, and GPS coordinates.
"""

import time
import random
import math
from datetime import datetime
import os
import sys

class DroneTelemetrySimulator:
    """Simulates realistic drone flight telemetry"""
    
    def __init__(self):
        # Initial drone state
        self.altitude = 0.0  # meters
        self.speed = 0.0  # km/h
        self.battery = 100.0  # percentage
        self.latitude = 17.4065  # Hyderabad coordinates
        self.longitude = 78.4772
        self.heading = 0.0  # degrees
        self.flight_time = 0  # seconds
        self.flight_mode = "STABILIZE"
        self.satellites = 12
        
        # Flight simulation parameters
        self.max_altitude = 120.0  # meters
        self.max_speed = 60.0  # km/h
        self.battery_drain_rate = 3.33  # %/second (100% in 30s)
        
    def simulate_flight_phase(self):
        """Determine current flight phase based on time"""
        if self.flight_time < 5:
            return "TAKEOFF"
        elif self.flight_time < 10:
            return "CLIMBING"
        elif self.flight_time < 20:
            return "CRUISE"
        elif self.flight_time < 25:
            return "DESCENDING"
        else:
            return "LANDING"
    
    def update_telemetry(self):
        """Update all telemetry values based on flight phase"""
        phase = self.simulate_flight_phase()
        self.flight_mode = phase
        
        # Altitude simulation
        if phase == "TAKEOFF":
            self.altitude += random.uniform(3, 5)
        elif phase == "CLIMBING":
            self.altitude += random.uniform(8, 12)
        elif phase == "CRUISE":
            self.altitude += random.uniform(-2, 2)  # Maintain altitude
        elif phase == "DESCENDING":
            self.altitude -= random.uniform(8, 10)
        elif phase == "LANDING":
            self.altitude -= random.uniform(4, 6)
        
        # Ensure altitude bounds
        self.altitude = max(0, min(self.altitude, self.max_altitude))
        
        # Speed simulation
        if phase == "TAKEOFF":
            self.speed = random.uniform(10, 20)
        elif phase == "CLIMBING":
            self.speed = random.uniform(25, 35)
        elif phase == "CRUISE":
            self.speed = random.uniform(40, 50)
        elif phase == "DESCENDING":
            self.speed = random.uniform(20, 30)
        elif phase == "LANDING":
            self.speed = random.uniform(5, 15)
        
        # Battery drain
        self.battery -= self.battery_drain_rate
        self.battery = max(0, self.battery)
        
        # GPS coordinates (simulate movement)
        # Move slightly in a realistic pattern
        self.latitude += random.uniform(-0.0001, 0.0001)
        self.longitude += random.uniform(-0.0001, 0.0001)
        
        # Heading changes
        self.heading += random.uniform(-5, 5)
        self.heading = self.heading % 360
        
        # GPS satellites (realistic variation)
        self.satellites = random.randint(10, 15)
        
        self.flight_time += 1
    
    def get_battery_status(self):
        """Return battery status indicator"""
        if self.battery > 60:
            return "GOOD"
        elif self.battery > 30:
            return "MODERATE"
        elif self.battery > 15:
            return "LOW"
        else:
            return "CRITICAL"
    
    def format_gps(self):
        """Format GPS coordinates"""
        lat_dir = "N" if self.latitude >= 0 else "S"
        lon_dir = "E" if self.longitude >= 0 else "W"
        return f"{abs(self.latitude):.6f}°{lat_dir}, {abs(self.longitude):.6f}°{lon_dir}"
    
    def display_telemetry(self):
        """Display telemetry data in formatted output"""
        # Clear screen (cross-platform)
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # Header
        print("=" * 80)
        print("  CDPL CHAKRAVYUHA DYNAMICS - DRONE TELEMETRY SYSTEM".center(80))
        print("=" * 80)
        print()
        
        # Time and mode
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"  Timestamp: {timestamp}                Flight Time: {self.flight_time}s / 30s")
        print(f"  Flight Mode: {self.flight_mode.ljust(15)}        Satellites: {self.satellites}")
        print()
        
        # Primary telemetry
        print("  PRIMARY TELEMETRY DATA")
        print("  " + "-" * 76)
        
        # Altitude
        alt_bar = self.create_bar(self.altitude, self.max_altitude, 30)
        print(f"  Altitude:     {self.altitude:6.2f} m     [{alt_bar}]")
        
        # Speed
        speed_bar = self.create_bar(self.speed, self.max_speed, 30)
        print(f"  Speed:        {self.speed:6.2f} km/h  [{speed_bar}]")
        
        # Battery
        battery_status = self.get_battery_status()
        battery_bar = self.create_bar(self.battery, 100, 30)
        battery_color = self.get_battery_color()
        print(f"  Battery:      {self.battery:6.2f} %     [{battery_bar}] {battery_status}")
        
        # Heading
        heading_arrow = self.get_heading_arrow()
        print(f"  Heading:      {self.heading:6.2f}°     {heading_arrow}")
        
        print()
        
        # GPS Information
        print("  GPS COORDINATES")
        print("  " + "-" * 76)
        print(f"  Location:     {self.format_gps()}")
        print(f"  Latitude:     {self.latitude:.6f}°")
        print(f"  Longitude:    {self.longitude:.6f}°")
        
        print()
        
        # Status indicators
        print("  SYSTEM STATUS")
        print("  " + "-" * 76)
        status_indicators = [
            ("GPS Lock", "✓ ACTIVE" if self.satellites >= 4 else "✗ SEARCHING"),
            ("Battery", f"✓ {battery_status}"),
            ("Motors", "✓ ARMED" if self.flight_time > 0 else "✗ DISARMED"),
            ("Sensors", "✓ HEALTHY")
        ]
        
        for label, value in status_indicators:
            print(f"  {label.ljust(15)} {value}")
        
        print()
        print("=" * 80)
        print(f"  Remaining Time: {30 - self.flight_time} seconds".center(80))
        print("=" * 80)
    
    def create_bar(self, value, max_value, length=20):
        """Create a visual progress bar"""
        filled = int((value / max_value) * length)
        bar = "█" * filled + "░" * (length - filled)
        return bar
    
    def get_battery_color(self):
        """Return battery status color indicator"""
        if self.battery > 60:
            return "🟢"
        elif self.battery > 30:
            return "🟡"
        elif self.battery > 15:
            return "🟠"
        else:
            return "🔴"
    
    def get_heading_arrow(self):
        """Return directional arrow based on heading"""
        if 337.5 <= self.heading or self.heading < 22.5:
            return "↑ N"
        elif 22.5 <= self.heading < 67.5:
            return "↗ NE"
        elif 67.5 <= self.heading < 112.5:
            return "→ E"
        elif 112.5 <= self.heading < 157.5:
            return "↘ SE"
        elif 157.5 <= self.heading < 202.5:
            return "↓ S"
        elif 202.5 <= self.heading < 247.5:
            return "↙ SW"
        elif 247.5 <= self.heading < 292.5:
            return "← W"
        else:
            return "↖ NW"
    
    def run_simulation(self):
        """Run the 30-second telemetry simulation"""
        print("\n" + "=" * 80)
        print("  INITIALIZING DRONE TELEMETRY SYSTEM...".center(80))
        print("=" * 80)
        time.sleep(2)
        
        try:
            for _ in range(30):
                self.update_telemetry()
                self.display_telemetry()
                time.sleep(1)
            
            # Final message
            print("\n")
            print("=" * 80)
            print("  FLIGHT COMPLETE - DRONE LANDED SAFELY".center(80))
            print("=" * 80)
            print(f"\n  Total Flight Time: 30 seconds")
            print(f"  Final Altitude: {self.altitude:.2f} m")
            print(f"  Remaining Battery: {self.battery:.2f}%")
            print(f"  Final Location: {self.format_gps()}")
            print("\n  Thank you for using CDPL Telemetry System!")
            print("=" * 80 + "\n")
            
        except KeyboardInterrupt:
            print("\n\n  Simulation interrupted by user.")
            print("  Emergency landing initiated...\n")

def main():
    """Main function to run the simulator"""
    print("\n" + "=" * 80)
    print("  CDPL CHAKRAVYUHA DYNAMICS".center(80))
    print("  Drone Telemetry Simulator".center(80))
    print("  Building India's Autonomy Backbone".center(80))
    print("=" * 80)
    print("\n  Developer: V. Sri Ram Reddy")
    print("  Role: CSWE Intern (Software)")
    print("  Task: Real-time Drone Telemetry Display")
    print("\n" + "=" * 80)
    
    input("\n  Press ENTER to start simulation...")
    
    # Create and run simulator
    simulator = DroneTelemetrySimulator()
    simulator.run_simulation()

if __name__ == "__main__":
    main()
