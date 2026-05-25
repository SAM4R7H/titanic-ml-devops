#!/bin/bash

# =====================================================================
# DEVOPS SYSTEM RUNTIME HEALTH MONITORING TOOL
# Optimized for Lean Implementations (Lubuntu / Rootless Podman / 4GB RAM)
# =====================================================================

# Configuration parameters
URL="http://localhost:5000"
CONTAINER_NAME="titanic-production"

echo "================================================="
echo "       AUTOMATED INFRASTRUCTURE HEALTH CORE      "
echo "================================================="
echo "Scan Execution Timestamp : $(date)"
echo "Target Host Address     : $URL"
echo "Monitored Container Node : $CONTAINER_NAME"
echo "-------------------------------------------------"

# LAYER 1: VIRTUAL RUNTIME CONTEXT CHECK (PODMAN STATS)
echo "[CHECK 1: Container Engine Layer]"

# Query Podman quietly to find if the container ID exists and is active
if [ "$(podman ps -q -f name=$CONTAINER_NAME)" ]; then
    echo "✔ STATUS: ACTIVE (RUNNING)"
    
    # Dynamically extract resource footprints to show efficiency in your report
    echo "--> System Metrics Allocation:"
    podman stats $CONTAINER_NAME --no-stream --format "    CPU Usage: {{.CPUPerc}} | Memory Footprint: {{.MemUsage}}"
else
    echo "✘ STATUS: CRITICAL FAULT (STOPPED OR REMOVED)"
fi

echo "-------------------------------------------------"

# LAYER 2: APPLICATION SERVICE ENPOINT CHECK (HTTP HANDSHAKE)
echo "[CHECK 2: Web API Application Layer]"

# Issue a silent curl drop tracking solely the network response status code
HTTP_STATUS=$(curl -s -o /dev/null -w "%{http_code}" --connect-timeout 4 $URL)

if [ "$HTTP_STATUS" -eq 200 ]; then
    echo "✔ STATUS: APP HEALTHY (HTTP 200 OK)"
    echo "--> Endpoint is actively handling prediction models routing."
elif [ "$HTTP_STATUS" -eq 000 ]; then
    echo "✘ STATUS: APP CONNECTION REFUSED (Web Service Down)"
else
    echo "✘ STATUS: APP UNHEALTHY (HTTP ERROR STATUS: $HTTP_STATUS)"
fi

echo "================================================="
# ./monitor.sh