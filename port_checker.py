import socket

def check_port(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex((host, port))
    s.close()
    if result == 0:
        return "OPEN"
    else:
        return "CLOSED"

print("=== Port Status Checker ===")
print("Scanning only 127.0.0.1")
print("")

host = "127.0.0.1"
ports = [22, 80, 443, 3306, 8000, 8080]

for port in ports:
    status = check_port(host, port)
    print(f"Port {port}: {status}")

print("")
print("Done")
