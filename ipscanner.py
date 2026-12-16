import socket
import threading

def service_name(port):
    try:
        return socket.getservbyport(port)
    except OSError:
        return "unknown"
def scan(host, port):
    s = socket.socket()
    s.settimeout(0.5)
    if s.connect_ex((host, port)) == 0:
        print(f"port {port} open - service: {service_name(port)}")
    s.close()

host = "127.0.0.1"
threads = []

for p in range(1, 1000):
    t = threading.Thread(target=scan, args=(host, p))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

print("scan finished")