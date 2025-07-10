from scapy.layers.inet import *
from scapy.all import *

def syn_stealth_scan(ip_address: str, port: int) -> str|PermissionError:
    try:
        # Random source port mimics real traffic, avoids port conflicts and prevents reuse of the same port
        source_port = RandShort() # number between 0-65535
        ip = IP(dst=ip_address)
        syn = TCP(sport=source_port, dport=port, flags="S")
        
        response = sr1(ip/syn, timeout=2, verbose=0)
        print(response)

        if response is None:
            line = f"Port {port}: Filtered"
            print(line)
            return line
        elif response.haslayer("TCP"):
            tcp_flags = response.getlayer("TCP").flags
            
            if tcp_flags == 0x12: # SYN-ACK hexadecimal (0x02 + 0x10)
                line = f"Port {port}: Open"
        
                reset = IP(dst=ip_address)/TCP(sport=source_port, dport=port, flags="R")
                sr1(reset, timeout=1, verbose=0)

                print(line)
                return line
            elif tcp_flags == 0x14: # RST-ACK hexadecimal (0x04 + 0x10)
                line = f"Port {port}: Closed"
                print(line)
                return line
        elif response.haslayer("ICMP"): # Internet Control Message Protocol - error reporting and diagnostics
            line = f"Port {port}: Filtered"
            print(line)
            return line
        else:
            line = f"Port {port}: Unexpected response"
            print(line)
            return line
    except PermissionError:
        return PermissionError
