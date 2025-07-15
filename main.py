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
    parser.add_argument("-f", nargs="?", const="__MISSING__", help="Save output to file (provide filename after flag)")

    args = parser.parse_args()

    if args.p == None:
        print("Please specify ports!\n")
        print(parser.print_help())
        return
    
    if not(args.tcp | args.udp | args.s):
        print("Please specify scan method!\n")
        print(parser.print_help())
        return
    
    if args.f == "__MISSING__":
        print("Please specify filename!\n")
        print(parser.print_help())
        return
    
    ports = parse_ports(args.p)
    if ports == ValueError:
        print(f"Error: Specified ports {args.p} are not valid. Please try again.")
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

        os_detection = tcp_os_detection(results)
        results.append(os_detection)
        print(os_detection)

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

        os_guess = ""

        for port in ports:
            result, os_guess = syn_stealth_scan(args.ip, port)
            if result == PermissionError:
                print("Permission error. Use 'sudo' at the beginning of the commmand.")
                print(parser.print_help())
                return

            results.append(result)

        if os_guess != None:
            results.append(os_guess)
            print(os_guess)

    # Save output to a file
    if args.f and args.f != "__MISSING__":
        filename = unique_filename(args.f)

        with open(filename, "w") as file:
            for line in results:
                file.write(line + "\n")
            file.close()
        print(f"Result written to file: {filename}")

main()