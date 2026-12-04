# Credential Stuffing Detection Lab

## Project Overview
A hands-on cybersecurity lab demonstrating SIEM-based detection of repeated failed authentication attempts using Elasticsearch and Kibana.

## Tools Used
- Python
- Elasticsearch
- Kibana
- KQL
- JSON
- Ubuntu Linux

## Project Files
- generate_events.py – Generates synthetic authentication events.
- sample_events.json – Contains 8 sample authentication events.
- credential_stuffing_query.kql – Contains the failed-login detection query.
- detection_rule.md – Documents the Kibana threshold detection rule.

## Detection Logic
The detection rule identifies repeated failed authentication attempts from the same source IP.

- Event category: authentication
- Event outcome: failure
- Grouping field: source.ip
- Threshold: 5 attempts
- Time window: 2 minutes
- Severity: High

## Practical Work
1. Generated synthetic authentication events using Python.
2. Prepared JSON data for security-event analysis.
3. Created a KQL query for failed authentication events.
4. Configured a threshold-based detection rule in Kibana.
5. Explored security alerts and rule execution logs.

## Learning Outcomes
- Understanding authentication logs.
- Writing basic KQL queries.
- Understanding threshold-based detection.
- Learning SIEM alert monitoring.
- Analyzing suspicious login patterns.

## Disclaimer
All sample events in this repository are synthetic and created for educational purposes.

