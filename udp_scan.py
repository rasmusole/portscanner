from scapy.layers.inet import *
from scapy.all import *

def udp_scan(ip_address: str, port: int) -> str|PermissionError:
    try:
      packet = IP(dst=ip_address)/UDP(dport=port)
      response = sr1(packet, timeout=2, verbose=0)
      # print(response)
      
      if response is None:
        line = f"Port {port}: Open|Filtered"
        print(line)
        return line
      elif response.haslayer("ICMP"): # Internet Control Message Protocol - error reporting and diagnostics
          # Unreachable error
          if response.getlayer("ICMP").type == 3 and response.getlayer("ICMP").code == 3:
            line = f"Port {port}: Closed"
            print(line)
            return line
          else:
            line = f"Port {port}: Filtered"
            print(line)
            return line
      else:
        line = f"Port {port}: Open"
        print(line)
        return line
    except PermissionError:
       return PermissionError