import socket
import threading
import time
import platform

print("="*50)
print("   Advanced Port Scanner 🔍")
print("="*50)

target = input("Enter target (IP or domain): ")
start_port = int(input("Start port: "))
end_port = int(input("End port: "))

print(f"\nScanning {target}...\n")

start_time = time.time()
open_ports = []

common_ports = {
    21: "FTP",
    22: "SSH",
    80: "HTTP",
    443: "HTTPS",
    3306: "MySQL"
}

def grab_banner(sock):
    try:
        sock.send(b"Hello\r\n")
        return sock.recv(1024).decode().strip()
    except:
        return "No banner"

def scan_port(port):
    try:
        s = socket.socket()
        s.settimeout(1)

        result = s.connect_ex((target, port))

        if result == 0:
            service = common_ports.get(port, "Unknown")

            banner = grab_banner(s)

            print(f"[OPEN] {port} ({service}) | {banner}")

            open_ports.append(port)

        s.close()

    except:
        pass

threads = []

for port in range(start_port, end_port + 1):
    t = threading.Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

# OS Guess (بسيط)
def guess_os():
    try:
        ttl = socket.gethostbyname(target)
        if ttl:
            return "Unknown (Basic Scan)"
    except:
        return "Unknown"

end_time = time.time()

print("\n" + "="*50)
print("Scan Completed ✅")
print(f"Time: {end_time - start_time:.2f} sec")
print(f"Open ports: {open_ports}")
print(f"OS Guess: {guess_os()}")
print("="*50)