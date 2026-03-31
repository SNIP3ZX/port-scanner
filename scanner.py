import socket

target = input("Target (IP or Domain): ")

try: 
  ip = socket.gethostbyname(target)
except socket.gaierror:
  print("Could not resolve target")
  exit()

for port in range(1, 1025):
  s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
  s.settimeout(0.5)

if s.connect_ex((ip, port)) == 0:
  print(f"Port {port} found")

s.close()
