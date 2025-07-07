import socket

def tcp_scan(ip_address: str, port: int) -> str:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(3)

    result = sock.connect_ex((ip_address, port))
    line = ""
    print(result)

    if result == 0:
        if port == 80 | port == 8080 | port == 443:
            http_request = "GET / HTTP/1.0\r\nHost: {}\r\n\r\n".format(ip_address)
            sock.sendall(http_request)

        service = sock.recv(8192).decode(errors="replace").strip()
        line = f"Port {port}: Open - {service}"
        print(line)
    elif result == 111:
        line = f"Port {port}: Closed"
        print(line)
    else:
        line = f"Port {port}: Filtered"
        print(line)
        
    sock.close()
    return line