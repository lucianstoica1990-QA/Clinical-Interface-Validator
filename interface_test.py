import time
import random

def simulate_real_interface(sample_id, test_type):
    # 1. HL7-style order message (Standard communication format)
    order_msg = f"MSH|^~\&|LIS|LAB|PID||{sample_id}|OBR|||{test_type}|"
    
    # 2. THE STRESS TEST: Simulate connection stability (80% success rate)
    # This is to test how the system handles failures
    is_working = random.random() < 0.8
    
    if is_working:
        # Normal network delay (0.5 to 2.0 seconds)
        wait_time = random.uniform(0.5, 2.0)
    else:
        # Simulated connection drop or lag (exceeds the 5s limit)
        wait_time = random.uniform(5.5, 8.0) 

    time.sleep(wait_time)

    # 3. THE QA CHECK: Validate if ACK was received within the 5s safety limit
    if wait_time <= 5.0:
        return True, wait_time
    else:
        return False, wait_time

# --- AUTOMATED BATCH TESTING (The Quality Report) ---
print(">>> Starting Automated Interface Stress Test (10 Samples) <<<")
results = {"Passed": 0, "Failed": 0}

for i in range(1, 11):
    sample_id = f"2026-LAB-{i:03d}" # Generates IDs like 2026-LAB-001
    success, duration = simulate_real_interface(sample_id, "GLU")
    
    if success:
        results["Passed"] += 1
        print(f"[PASS] Sample {sample_id} - ACK received in {duration:.2f}s")
    else:
        results["Failed"] += 1
        print(f"[FAIL] Sample {sample_id} - TIMEOUT ERROR after {duration:.2f}s!")

# --- FINAL SUMMARY ---
print("-" * 40)
print(f"QUALITY REPORT SUMMARY (Date: 2026-01-28)")
print(f"Total Probes Processed: 10")
print(f"Successful Transfers: {results['Passed']}")
print(f"Connection Failures: {results['Failed']}")
print(f"Success Rate: {(results['Passed']/10)*100}%")
print("-" * 40)