import pandas as pd
import numpy as np
from datetime import datetime

def detect_anomalies(logfile):
    print(f"Analyzing {logfile} for anomalies...")
    try:
        df = pd.read_csv(logfile)
    except Exception as e:
        print(f"Error reading {logfile}: {e}")
        return

    if df.empty:
        print("No data to analyze.")
        return

    # Feature Engineering: Convert length to numeric
    df['length'] = pd.to_numeric(df['length'], errors='coerce').fillna(0)

    # Simple Statistical Anomaly Detection: Z-Score for packet length
    mean_len = df['length'].mean()
    std_len = df['length'].std()

    if std_len == 0:
        df['z_score'] = 0
    else:
        df['z_score'] = (df['length'] - mean_len) / std_len

    # Identify anomalies where z-score > 2 (2 standard deviations for demonstration)
    anomalies = df[np.abs(df['z_score']) > 2].copy()

    # Classify by severity
    anomalies['severity'] = 'MEDIUM'
    anomalies.loc[np.abs(anomalies['z_score']) > 3, 'severity'] = 'HIGH'

    print(f"Detection complete. Found {len(anomalies)} anomalies.")

    if not anomalies.empty:
        print("\n--- Anomaly Report ---")
        print(anomalies[['timestamp', 'source_ip', 'destination_ip', 'length', 'severity']])
        anomalies.to_csv('anomalies_detected.csv', index=False)
        print("\nReport saved to anomalies_detected.csv")
    else:
        print("No significant anomalies detected.")

if __name__ == "__main__":
    # Create a dummy dataset if parsed_logs.csv doesn't exist for demo purposes
    import os
    if not os.path.exists('parsed_logs.csv'):
        print("Creating sample data...")
        data = {
            'timestamp': ['2023-10-01 10:00:01', '2023-10-01 10:00:02', '2023-10-01 10:00:03', '2023-10-01 10:00:04', '2023-10-01 10:00:05', '2023-10-01 10:00:06', '2023-10-01 10:00:07', '2023-10-01 10:00:08'],
            'source_ip': ['192.168.1.10', '192.168.1.11', '10.0.0.5', '192.168.1.10', '192.168.1.12', '192.168.1.13', '192.168.1.14', '192.168.1.15'],
            'destination_ip': ['8.8.8.8', '192.168.1.1', '192.168.1.1', '8.8.8.8', '8.8.8.8', '8.8.8.8', '8.8.8.8', '8.8.8.8'],
            'protocol': ['TCP', 'UDP', 'TCP', 'TCP', 'TCP', 'TCP', 'TCP', 'TCP'],
            'length': [64, 128, 15000, 64, 60, 62, 58, 66], # 15000 is an anomaly
            'info': ['GET /', 'DNS query', 'Data exfiltration attempt?', 'ACK', 'GET /index.html', 'GET /style.css', 'GET /logo.png', 'GET /favicon.ico']
        }
        pd.DataFrame(data).to_csv('parsed_logs.csv', index=False)

    detect_anomalies('parsed_logs.csv')
