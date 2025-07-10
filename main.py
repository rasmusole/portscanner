import argparse

from stealth_scan import *
from tcp_scan import *
from udp_scan import *
from utils import *

def main():
    parser = argparse.ArgumentParser(usage="sudo python main.py <ip> [options]")
    parser.add_argument("ip", help="Target IP address")
    parser.add_argument("-p", help="Ports to scan (single, multiple comma-separated or range)")
    parser.add_argument("-tcp", help="TCP connect scan", action="store_true")
    parser.add_argument("-udp", help="UDP scan", action="store_true")
    parser.add_argument("-s", help="SYN stealth scan", action="store_true")
    parser.add_argument("-f", help="Save output to file (provide filename after flag)")

    args = parser.parse_args()

    if args.p == None:
        print("Please specify ports!\n")
        print(parser.print_help())
        return
    
    if not(args.tcp | args.udp | args.s):
        print("Please specify scan method!\n")
        print(parser.print_help())
        return
    
    ports = parse_ports(args.p)
    if ports == ValueError:
        print(f"Error: Given ports {args.p} are not valid. Please try again.")
        print(parser.print_help())
        return

    results = []

    # TCP connect scan
    if args.tcp:
        line = f"Scanning ports {args.p} on {args.ip} - TCP"
        print(line)
        results.append(line)
        for port in ports:
            result = tcp_scan(args.ip, port)
            results.append(result)

    # UDP scan
    if args.udp:
        line = f"Scanning ports {args.p} on {args.ip} - UDP"
        print(line)
        results.append(line)
        for port in ports:
            result = udp_scan(args.ip, port)
            if result == PermissionError:
                print("Permission error. Use 'sudo' at the beginning of the commmand.")
                print(parser.print_help())
                return

            results.append(result)

    # SYN stealth scan
    if args.s:
        line = f"Scanning ports {args.p} on {args.ip} - SYN stealth scan"
        print(line)
        results.append(line)
        for port in ports:
            result = syn_stealth_scan(args.ip, port)
            if result == PermissionError:
                print("Permission error. Use 'sudo' at the beginning of the commmand.")
                print(parser.print_help())
                return

            results.append(result)

    # Save output to a file
    if args.f:
        with open(str(args.f), "w") as file:
            for line in results:
                file.write(line + "\n")
            file.close()
        print(f"Result written to file: {args.f}")

main()