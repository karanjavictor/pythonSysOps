# simple log error counter

try:
    log_file = open("sample_log.txt", "r")  # Move this INSIDE try block
    lines = log_file.readlines()

    # count errors
    error_count = 0
    critical_count = 0

    print("Starting log analysis...")
    print("-----------------------")

    for line in lines:
        if "ERROR" in line:
            error_count += 1
            print(f"Error found: {line.strip()}")
        if "CRITICAL" in line:
            critical_count += 1
            print(f"Critical error found: {line.strip()}")

    # summary report
    print("-----------------------")
    print(f"Total ERROR entries: {error_count}")
    print(f"Total CRITICAL entries: {critical_count}")
    print(f"TOTAL ERRORS FOUND: {error_count + critical_count}")
    
    log_file.close()
    
except FileNotFoundError:
    print("Log file not found. Please ensure 'sample_log.txt' exists in the same directory.")
    print(f"Current directory: {__file__}")
except Exception as e:
    print(f"An error occurred: {e}")