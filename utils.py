import os

def parse_ports(target_ports: str) -> list[int]|ValueError:
    if "," in target_ports:
        ports = target_ports.split(",")

        try:
            port_list = list(map(int, ports))
        except ValueError:
            return ValueError
        
        return port_list
    elif "-" in target_ports:
        ports = target_ports.split("-")
        port_list = []

        try:
            for port in range(int(ports[0]), int(ports[1])+1):
                port_list.append(port)
        except ValueError:
            return ValueError
        
        return port_list
    else:
        port = []
        try:
            port.append(int(target_ports))
        except ValueError:
            return ValueError
        
        return port

def unique_filename(filename: str) -> str:
    pathname, ext = os.path.splitext(filename)
    counter = 1

    while os.path.exists(filename):
        counter += 1
        filename = f"{pathname}-{str(counter)}{ext}"
    
    return filename

def tcp_os_detection(results: list[str]) -> str:
    os_guess = ""
    os_undetermined = ""

    for result in results:
        if "Ubuntu" in result or "Debian" in result or "Apache" in result:
            os_guess = "OS detection: most likely Linux"
        elif "Microsoft" in result or "IIS" in result:
            os_guess = "OS detection: most likely Windows"
        else:
            os_undetermined = "OS detection: could not be determined"

    if os_guess != "":
        return os_guess
    else:
        return os_undetermined
