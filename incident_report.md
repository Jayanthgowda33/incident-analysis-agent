# 🚨 Incident Report

## 🔹 Services Impacted
['payments', 'orders']

## 🔹 Severity
high

## 🔹 Timeline
- LOG: logs/orders.log:L3 -> [2026-01-17 10:41:30] ERROR: Failed to process order
- LOG: logs/orders.log:L4 -> [2026-01-17 10:41:32] ERROR: Payment service not responding
- LOG: logs/orders.log:L6 -> [2026-01-17 10:43:00] ERROR: Order retry failed
- LOG: logs/orders.log:L7 -> [2026-01-17 10:44:15] ERROR: Timeout while confirming order
- METRIC: metrics.csv:2026-01-17T10:42:00Z latency=800 error_rate=15
- METRIC: metrics.csv:2026-01-17T10:43:00Z latency=600 error_rate=12

## 🔹 Hypotheses
- payments service timeout
