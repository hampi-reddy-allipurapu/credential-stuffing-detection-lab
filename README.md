# Credential Stuffing Detection Lab

## Project Overview
This project demonstrates a basic SIEM detection workflow using Elasticsearch and Kibana to identify repeated failed authentication attempts that may indicate credential stuffing or brute-force activity.

## Tools and Technologies
- Elasticsearch
- Kibana
- ELK Stack
- KQL (Kibana Query Language)
- Linux (Ubuntu)

## Detection Logic
A Kibana threshold detection rule was configured with the following conditions:

- **Event category:** Authentication
- **Event outcome:** Failure
- **Grouping field:** `source.ip`
- **Threshold:** 5 or more failed attempts
- **Configured time window:** Last 2 minutes
- **Rule execution interval:** Every 1 minute
- **Severity:** High

The rule searches for repeated failed authentication events from the same source IP address.

## Practical Work
1. Explored authentication events in Elasticsearch.
2. Created a threshold-based detection rule in Kibana.
3. Configured the rule to group failed login events by source IP.
4. Tested the detection workflow and observed an alert in Kibana.
5. Explored rule execution logs and alert monitoring.

## Learning Outcomes
- Understanding SIEM-based security monitoring.
- Learning how to identify repeated failed login attempts.
- Understanding threshold-based detection rules.
- Using Kibana to monitor security alerts.
- Learning basic authentication-event investigation.

## Project Status
Completed beginner-level hands-on detection lab.

**Note:** This is a learning project. Detection results depend on the events and data ingested into Elasticsearch. The configured detection window is 2 minutes.
