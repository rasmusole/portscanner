from scapy.layers.inet import *
from scapy.all import *

def syn_stealth_scan(ip_address: str, port: int) -> str|PermissionError:
    try:
        # Random source port mimics real traffic, avoids port conflicts and prevents reuse of the same port
        source_port = RandShort() # number between 0-65535
        ip = IP(dst=ip_address)
        syn = TCP(sport=source_port, dport=port, flags="S")
        
        response = sr1(ip/syn, timeout=2, verbose=0)
        # print(response)

        if response is None:
            line = f"Port {port}: Filtered"
            print(line)
            return line, None
        elif response.haslayer("TCP"):
            tcp_flags = response.getlayer("TCP").flags

            resp = str(response)
            service = resp[resp.find(":")+1:resp.find(">")-1]
            if service.isnumeric():
                service = "could not determine service"
            
            if tcp_flags == 0x12: # SYN-ACK hexadecimal (0x02 + 0x10)

                line = f"Port {port}: Open - {service}"
                os_detection = ""
        
                ttl = response.ttl # How many routers a packet can traverse before being dropped
                window_size = response[TCP].window # The amount of data a host is willing to receive without acknowledgment

                if ttl >= 120 and window_size in (64240, 65535):
                    os_detection = "OS detection: most likely Windows"
                elif ttl <= 64 and window_size in range(5720, 65535):
                    os_detection = "OS detection: most likely Linux"
                elif ttl <=64 or ttl == 255 and window_size == 65535:
                    os_detection = "OS detection: most likely Unix/BSD/macOS"
                else: 
                    os_detection = "OS detection: could not be determined"

                reset = IP(dst=ip_address)/TCP(sport=source_port, dport=port, flags="R")
                sr1(reset, timeout=1, verbose=0)

                print(line)
                return line, os_detection
            elif tcp_flags == 0x14: # RST-ACK hexadecimal (0x04 + 0x10)
                line = f"Port {port}: Closed - {service}"

                print(line)
                return line, None
        elif response.haslayer("ICMP"): # Internet Control Message Protocol - error reporting and diagnostics
            line = f"Port {port}: Filtered"
            print(line)
            return line, None
        else:
            line = f"Port {port}: Unexpected response"
            print(line)
            return line, None
    except PermissionError:
        return PermissionError
