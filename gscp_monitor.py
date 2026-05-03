import time
import random
import sqlite3
import shutil
from datetime import datetime

class SupplyChainMonitor:
    def __init__(self, vessel_name, destination):
        self.vessel = vessel_name
        self.destination = destination
        self.db_name = "gscp_storage.db"
        self._initialize_database()

    def _initialize_database(self):
        """Creates the database and table if they don't exist."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS vessel_telemetry (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT, 
                    vessel TEXT, 
                    status TEXT, 
                    waves REAL, 
                    fuel REAL, 
                    engine_temp INTEGER
                )
            ''')
            conn.commit()

    def fetch_telemetry(self):
        """Simulates IoT sensor data."""
        return {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "fuel": round(random.uniform(85, 98), 2),
            "waves": round(random.uniform(0.5, 6.5), 2),
            "engine_temp": random.randint(70, 110)
        }

    def analyze_risks(self, data):
        """Logic engine to determine vessel status."""
        if data['waves'] > 5.5: return "CRITICAL: STORM_DELAY"
        if data['engine_temp'] > 105: return "WARNING: ENGINE_OVERHEAT"
        return "STABLE"

    def save_to_db(self, data, status):
        """Persistence layer: Saves telemetry to SQLite."""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO vessel_telemetry (timestamp, vessel, status, waves, fuel, engine_temp)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (data['timestamp'], self.vessel, status, data['waves'], data['fuel'], data['engine_temp']))
            conn.commit()

    def generate_report(self):
        """Generates a text report and creates a physical database backup."""
        print("\n[SYSTEM] Generating Sovereign Audit Report...")
        
        # 1. Automated Database Backup
        backup_name = f"backup_vessel_data_{datetime.now().strftime('%Y%m%d_%H%M')}.db"
        shutil.copy2(self.db_name, backup_name)
        print(f"📦 Database snapshot created: {backup_name}")

        # 2. Querying Analytics
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*), AVG(waves), AVG(fuel) FROM vessel_telemetry")
            total, avg_waves, avg_fuel = cursor.fetchone()
            
            cursor.execute("SELECT status, COUNT(*) FROM vessel_telemetry GROUP BY status")
            breakdown = cursor.fetchall()

        # 3. Writing the Report File
        report_name = f"VOYAGE_REPORT_{datetime.now().strftime('%Y%m%d')}.txt"
        with open(report_name, "w") as f:
            f.write(f"--- GSCP SOVEREIGN AUDIT REPORT ---\n")
            f.write(f"Generated: {datetime.now()}\n")
            f.write(f"Vessel: {self.vessel} | Destination: {self.destination}\n")
            f.write(f"-----------------------------------\n")
            f.write(f"Total Telemetry Points: {total}\n")
            f.write(f"Average Wave Height: {avg_waves:.2f}m\n")
            f.write(f"Average Fuel Efficiency: {avg_fuel:.2f}%\n\n")
            f.write(f"RISK BREAKDOWN:\n")
            for stat, count in breakdown:
                f.write(f"- {stat}: {count}\n")
        
        print(f"✅ Report saved as: {report_name}")

    def run_monitor(self):
        """Main loop: Runs until interrupted by Ctrl+C."""
        print(f"\n--- GSCP ACTIVE | Tracking: {self.vessel} ---")
        print(f"Destination: {self.destination} | Database: {self.db_name}\n")
        try:
            while True:
                data = self.fetch_telemetry()
                status = self.analyze_risks(data)
                print(f"[{data['timestamp']}] {self.vessel} -> {status} | Waves: {data['waves']}m")
                self.save_to_db(data, status)
                time.sleep(2)
        except KeyboardInterrupt:
            print("\n[INFO] Shutdown Initiated.")
            self.generate_report()

if __name__ == "__main__":
    # Initialize for the Pacific Horizon route
    gscp = SupplyChainMonitor("Pacific-Horizon-01", "Hamburg")
    gscp.run_monitor()
