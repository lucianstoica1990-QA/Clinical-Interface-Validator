# Automated Interface Stability Validator for Medical Devices

## 🏥 Overview
This project simulates and validates the communication interface between a **Laboratory Information System (LIS)** and a **Clinical Analyzer** (e.g., Roche, Siemens). It specifically tests the system's ability to handle connection timeouts and ensure data integrity under stress.

## 🚀 The Problem (Clinical Context)
In a regulated laboratory environment (ISO 15189), interface "freezes" can lead to:
* Delayed patient results.
* Potential data loss during peak hours.
* Manual intervention risks.

## 🛠️ Technical Solution
I developed a Python-based simulator that:
1. **Generates HL7-style messages** (MSH, PID, OBR, ACK).
2. **Simulates Real-World Latency:** Uses a 80/20 success-to-failure ratio to stress-test the connection.
3. **Validates Timeouts:** Enforces a **5.0s safety limit** for ACKs. Any response beyond this limit is flagged as a failure to prevent system hangs.

## 📊 Regulatory Alignment (QA/RA Perspective)
* **ISO 13485 / EU MDR:** This tool acts as a part of **Computer Systems Validation (CSV)**, ensuring the software handles "worst-case" scenarios.
* **Risk Management (ISO 14971):** By identifying connection failures automatically, we mitigate the risk of clinical data loss.

## 📈 Sample Output
```text
>>> Starting Automated Interface Stress Test (10 Samples) <<<
[PASS] Sample 2026-LAB-001 - ACK received in 1.20s
[FAIL] Sample 2026-LAB-002 - TIMEOUT ERROR after 7.80s!
...
Success Rate: 70.0%