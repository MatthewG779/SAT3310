import socket
from datetime import datetime

def run_scanner(target, port_range, output_file):
    print(f"Scanning target: {target}")
    
    with open(output_file, "w") as f:
        f.write(f"Port Scan Report for {target}\n")
        f.write(f"Started at: {datetime.now()}\n")
        f.write("-" * 30 + "\n")

        for port in port_range:
            # Create a TCP socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            # Set a short timeout so the scan doesn't hang
            sock.settimeout(0.5)
            
            # returns 0 if connection is successful (port is open)
            result = sock.connect_ex((target, port))
            status = "OPEN" if result == 0 else "CLOSED"
            
            output_line = f"Port {port}: {status}"
            print(output_line)
            f.write(output_line + "\n")
            
            sock.close()

        f.write("-" * 30 + "\n")
        f.write(f"Finished at: {datetime.now()}\n")

if __name__ == "__main__":
    # --- CONFIGURATION ---
    target_host = "127.0.0.1"      # Change to the IP to be scanned
    ports_to_scan = range(1, 1025) # Common ports 1-1024
    output_filename = "scan_results.txt"
    # ---------------------

    run_scanner(target_host, ports_to_scan, output_filename)
    print(f"\nScan complete. Results saved to {output_filename}")
