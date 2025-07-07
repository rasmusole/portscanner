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