import argparse

from stealth_scan import *
from tcp_scan import *
from udp_scan import *
from utils import *

def main():
    parser = argparse.ArgumentParser(usage="sudo python main.py <ip> [options]")
    parser.add_argument("ip", help="Target IP address")
    parser.add_argument("-p", help="Ports to scan (single, multiple comma-separated or range)")
    parser.add_argument("-tcp", help="TCP scan", action="store_true")
    parser.add_argument("-udp", help="UDP scan", action="store_true")
    parser.add_argument("-s", help="SYN stealth scan", action="store_true")
    parser.add_argument("-f", help="Save output to file (provide filename after flag)")

    args = parser.parse_args()

    if not(args.tcp | args.udp | args.s):
        print("Please provide scan mode and/or ports.\n")
        print(parser.print_help())
        return

    ports = parse_ports(str(args.p))
    if ports == ValueError:
        print(f"Error: Given port arguments {args.p} are not valid. Please try again.")
        return

    results = []

    if args.tcp:
        print(f"Scanning ports {args.p} on {args.ip} - TCP")
        for port in ports:
            result = tcp_scan(args.ip, port)
            results.append(result)

    if args.udp:
        print(f"Scanning ports {args.p} on {args.ip} - UDP")
        for port in ports:
            result = udp_scan(args.ip, port)
            if result == PermissionError:
                print("Permission error. Use 'sudo' at the beginning of the commmand.")
                return

            results.append(result)

    # stealth scan
    if args.s:
        print(f"Scanning ports {args.p} on {args.ip} - SYN stealth scan")
        for port in ports:
            result = syn_stealth_scan(args.ip, port)
            if result == PermissionError:
                print("Permission error. Use 'sudo' at the beginning of the commmand.")
                return

            results.append(result)

    # save output to file
    if args.f:
        with open(str(args.f), "w") as file:
            file.write(f"Scanning results for ports {args.p} on {args.ip}\n")
            for line in results:
                file.write(line + "\n")
            file.close()
        print(f"Result written to file: {args.f}")

main()