import socket

def tcp_scan(ip_address: str, port: int) -> str:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(3)

    result = sock.connect_ex((ip_address, port))
    # print(result)

    line = ""
    service = ""

    if result == 0:
        try:
            if port == 80 or port == 8080: # HTTP or HTTP-alt (localhost)
                http_request = f"GET / HTTP/1.1\r\nHost: {ip_address}\r\nConnection: close\r\n\r\n"
                sock.sendall(http_request.encode())
                service = sock.recv(4096).decode(errors="replace").strip()
                service = service.split("/")[0]
            else:
                service = sock.recv(4096).decode(errors="replace").strip()
        except TimeoutError:
            service = "Service detection timed out"

        line = f"Port {port}: Open - {service}"
        print(line)
    elif result == 111: # Connection refused
        line = f"Port {port}: Closed"
        print(line)
    else:
        line = f"Port {port}: Filtered"
        print(line)
        
    sock.close()
    return line