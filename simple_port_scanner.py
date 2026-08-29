"""
PORT SCANNER 

"""
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor
import socket 



target = input("Enter a target IP: ") # 127.0.0.1
ports_input = input("Enter ports: ") # some common ports = [21, 22, 23, 25, 80, 443, 3306, 8000]
pieces = ports_input.split(",")

ports_to_check = []
for p in pieces:
    try: 
        ports_to_check.append(int(p.strip()))
    except ValueError:
        print(f"'{p}' is not a valid port number, skipping it")
try:
    timeout = float(input("Enter timeout in seconds: "))
except ValueError:
    print("Invald timeout, using default of 0.5 seconds")
    timeout = 0.5

print(f"Scanning {target}...\n")

def scan_one_port(port):
    # Create a socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Give up after timeout if there's no answer
    sock.settimeout(timeout)
    
    # connect_ex tries to connect. It returns 0 if it succeeded.
    result = sock.connect_ex((target, port))

    sock.close()
    is_open = (result == 0)
    return (port, is_open)

# Save the results to a file
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"scan_{target}_{timestamp}.txt"

with open(filename, "w") as f:
    f.write(f"Scan of {target}\n")
    f.write(f"Ports checked: {ports_to_check}\n\n")

    with ThreadPoolExecutor(max_workers=50) as executor:
         results = executor.map(scan_one_port, ports_to_check)

open_count = 0
closed_count = 0

for port, is_open in results:
    if is_open:
        print(f"Port {port}: OPEN")
        open_count += 1
    else:
        print(f"Port {port}: closed")
        closed_count += 1

print(f"\nScanned {len(ports_to_check)} ports - {open_count} open, {closed_count} closed.")
