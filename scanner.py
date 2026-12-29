import socket
import sys

if len(sys.argv) != 2:
    sys.exit("Usage: python scanner.py <host>")

host = sys.argv[1]

for port in range(1, 1025):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        if s.connect_ex((host, port)) == 0:
            print(f"Port {port} is open")