#!/bin/bash

# log_parser.sh - Parses network logs and extracts key features for anomaly detection

LOG_FILE=$1

if [[ -z "$LOG_FILE" ]]; then
    echo "Usage: $0 <log_file>"
    exit 1
fi

if [[ ! -f "$LOG_FILE" ]]; then
    echo "Error: File $LOG_FILE not found."
    exit 1
fi

echo "timestamp,source_ip,destination_ip,protocol,length,info" > parsed_logs.csv

# Simple parser for a generic log format (e.g., syslog or basic capture log)
# Assuming space-separated values: Date Time Source Destination Protocol Length Info...
grep -E "([0-9]{1,3}\.){3}[0-9]{1,3}" "$LOG_FILE" | while read -r line; do
    # This is a simplified regex-based extractor
    TIMESTAMP=$(echo "$line" | awk '{print $1 " " $2}')
    SRC_IP=$(echo "$line" | grep -oE "([0-9]{1,3}\.){3}[0-9]{1,3}" | sed -n '1p')
    DST_IP=$(echo "$line" | grep -oE "([0-9]{1,3}\.){3}[0-9]{1,3}" | sed -n '2p')
    PROTO=$(echo "$line" | awk '{for(i=1;i<=NF;i++) if($i ~ /TCP|UDP|HTTP|SSH|ICMP/) print $i}' | head -n 1)
    LEN=$(echo "$line" | grep -oE "[0-9]+" | tail -n 1)
    INFO=$(echo "$line" | cut -d' ' -f7-)

    if [[ -n "$SRC_IP" && -n "$DST_IP" ]]; then
        echo "$TIMESTAMP,$SRC_IP,$DST_IP,$PROTO,$LEN,$INFO" >> parsed_logs.csv
    fi
done

echo "Parsing complete. Output saved to parsed_logs.csv"
