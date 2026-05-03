# Global Supply Chain Pulse (GSCP) - Project Documentation

## Project Overview
The **Global Supply Chain Pulse (GSCP)** is a professional-grade telemetry and risk-assessment system. It serves as a sophisticated technical "mask" for the Aegis initiative, demonstrating high-level data engineering competencies required for industrial roles (e.g., at Giga Berlin).

## Core Architecture
The project is built using **Object-Oriented Programming (OOP)** principles in Python, ensuring modularity, scalability, and clean code management.

### Key Components:
1.  **Ingestion Engine (`gscp_monitor.py`)**: 
    - Simulates real-time IoT sensors from cargo vessels[cite: 1].
    - Captures wave height, fuel levels, and engine temperatures[cite: 1].
2.  **Persistence Layer (SQLite)**: 
    - Stores all telemetry in a relational database (`gscp_storage.db`)[cite: 1].
    - Uses SQL for persistent storage, allowing data to survive system reboots[cite: 1].
3.  **Risk Analysis Logic**:
    - Automatically identifies "CRITICAL: STORM_DELAY" or "WARNING: ENGINE_OVERHEAT" based on incoming data streams[cite: 1].
4.  **Automated Reporting & BI**:
    - Generates a timestamped `VOYAGE_REPORT.txt` upon shutdown[cite: 1].
    - Summarizes total data points, averages, and risk occurrences using SQL `GROUP BY` aggregates[cite: 1].
5.  **Disaster Recovery**:
    - Implements automated database snapshots (`shutil` backups) to prevent data loss[cite: 1].

## Technical Skills Demonstrated
- **Python OOP**: Use of classes, methods, and private initialization[cite: 1].
- **SQL Mastery**: Table creation, data insertion, and complex aggregate queries (`AVG`, `COUNT`, `GROUP BY`)[cite: 1].
- **File I/O**: Automated generation of text-based executive summaries[cite: 1].
- **Environment Management**: Operation within a dedicated Linux terminal environment and Python virtual environment (`aegis_env`)[cite: 1].

## Usage Instructions
To start the monitor:
```bash
python3 gscp_monitor.py
