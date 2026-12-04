# Credential Stuffing Detection Rule

## Rule Name
Credential Stuffing - Repeated Failed Logins

## SIEM Tool
Elasticsearch and Kibana

## Rule Type
Threshold Rule

## Detection Query
event.category: authentication and event.outcome: failure

## Rule Configuration

- Grouping field: source.ip
- Threshold: 5 failed attempts
- Time window: 2 minutes
- Execution interval: 1 minute
- Severity: High
- Risk score: 73

## Detection Process

1. Elasticsearch stores authentication events.
2. Kibana searches for failed authentication events.
3. Events are grouped by source IP.
4. The threshold rule checks for five or more failures.
5. Matching activity can generate a security alert.

## Learning Outcomes

- SIEM monitoring
- KQL query basics
- Authentication event analysis
- Threshold-based detection
- Security alert investigation

## Note
This is a beginner-level cybersecurity lab.
Sample events are synthetic and intended for educational use.
