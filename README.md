# Port Prowler by Rasmus Olenius

## Table of Contents

-   [Overview](#overview)
-   [Setup instructions](#setup-instructions)
-   [Usage guide](#usage-guide)
-   [Essential concepts](#essential-concepts)

## Overview

<code style="color:red">IMPORTANT!</code> ONLY SCAN NETWORKS THAT YOU OWN OR HAVE PERMISSION TO SCAN!

This is a CLI tool for scanning specified ports on a target IP address. The tool determines if a port is open, closed or filtered. Depending on the scanning method, if a port's status is unclear, it can show that the port is 'open|filtered' meaning the port is open or filtered. The tool has three different scan methods: TCP connect scan, UDP scan and SYN stealth scan. The tool allows to write the results into a specified file. When doing the TCP connect scan or SYN scan, the tool also tries to determine the operating system and the services on the specified ports.

### Technologies used

-   Python + Scapy library for the port scanning tool
-   Git - version control (Gitea)
-   The tool was tested on a Metasploitable2 VM running in VirtualBox

## Setup instructions

1. **Clone the repository:**\
   `git clone https://gitea.kood.tech/rasmusolenius/port-prowler.git`

2. **Open the project in your IDE and open a terminal**

3. **Install python3, python3-pip and python3-venv, if you don't have these already:**\
   Pip is used for installing dependencies and venv stands for virtual environment.

    **WSL/Linux:** `sudo apt install python3 python3-pip python3-venv`

    **macOS using Homebrew:** `brew install python`

    **Version check - if you want to check which version you have installed:**\
     `python --version` or `python3 --version`

4. **Optional for WSL/Linux** - install python-is-python3, if you want to use python instead of python3 in the terminal. Example: `python main.py` instead of `python3 main.py`

    `sudo apt install python-is-python3`

5. **Initialize a virtual environment** (if python doesn't work in the terminal, try to use python3):\
   `python -m venv venv`

6. **Activate venv:**\
   **WSL/Linux/macOS:**
   `source venv/bin/activate`

7. **Install dependencies:**\
   `pip install -r requirements.txt`

8. **If you can't use the tool after these steps** -> check if you are using the correct interpreter. For example in VS Code you can press CTRL+Shift+P and then search for `Python: Select Interpreter`. Look for the interpreter with `venv/bin/python` or `venv/bin/python3`.

## Usage guide

You can test the tool by scanning your own IP address.

**WSL/Windows:** Open command prompt or PowerShell and run `ipconfig` and look for your IPv4 address.

**Linux/macOS:** `ifconfig -a | grep "inet"` in the terminal and look for the first IP address after inet.

### Usage

If you want to use the UDP or SYN stealth scan, please use sudo at the beginning to use raw packets. Otherwise there will be a PermissionError exception. After pressing enter type your sudo password.\
`sudo python main.py <ip> [options]`

If you want to use the TCP connect scan, you can run it without the sudo command.\
`python main.py <ip> [options]`

Examples:

`python main.py -help`\
`python main.py xxx.xxx.xxx.xxx -p 20-25 -tcp`\
`sudo python main.py xxx.xxx.xxx.xxx -p 80,443,8080 -s -f results.txt`\
`sudo python main.py xxx.xxx.xxx.xxx -p 53 -udp`

### Flags

-   -h -help --help -> usage message
-   -p -> specify the ports to scan (single, multiple comma-separated or range)
-   -tcp -> TCP connect scan
-   -udp -> UDP scan
-   -s -> SYN stealth scan
-   -f -> write results to a file, like -f results.txt

## Essential concepts

<details>
<summary><strong>What is a port and its role in networking?</strong></summary>
<em>A port is a software-based virtual point where network connections begin and end. The computer's operating system manages the ports. Ports allow computers to distinguish between different network traffic and are associated with specific services and processes. For example, port 80 is reserved for HTTP and port 443 for HTTPS. A user can browse the Internet and receive files (File Transfer Protocol) at the same time, because the services are on different ports.
</em>
</details>

<br>

<details>
<summary><strong>Why is it important to understand network topology and open ports in cybersecurity?</strong></summary>
<em>Understanding these things help with securing network communication and recognizing potential vulnerabilities. Network topology and open ports can reveal possible entry points for attackers to exploit, if not secured properly.
</em>
</details>

<br>

<details>
<summary><strong>What is the purpose and functionality of a port scanning tool like Nmap?</strong></summary>
<em>Nmap is tool for scanning networks to find hosts and services, assess security vulnerabilities and collect network device information. Nmap includes functionality like host discovery, port scanning, service/version detection, OS detection, security auditing, network inventory and scripting engine.
</em>
</details>

<br>

<details>
<summary><strong>How does the TCP protocol work and how is it used in port scanning?</strong></summary>
<em>TCP stands for Transmission Control Protocol and it's a Internet protocol that provides communication between applications and devices. The protocol is connection-oriented, which means it's reliable. TCP breaks down the data into packets and sequences them before delivering them to their destination. In port scanning depending on the method, TCP packets are sent or a connection is made to find open ports on a target system and then analyzing the responses.
</em>
</details>

<br>

<details>
<summary><strong>How does the UDP protocol work and how is it used in port scanning?</strong></summary>
<em>UDP stands for User Datagram Protocol, which is a connectionless protocol. Connectionless means it doesn't establish a connection before sending the data packets and UDP doesn't need acknowledgements or retransmissions for lost packets. In port scanning, UDP packets are sent to seek out open ports and the responses are analyzed.
</em>
</details>

<br>

<details>
<summary><strong>How does the SYN stealth scan work and how is it used in port scanning?</strong></summary>
<em>SYN scan is also known as a half-open scan. The scanning method tries to determine the port status without making a full TCP connection. For example, if a TCP synchronize (SYN) packet is sent to the target IP address on a specific port. If the port is open, the target responds with a synchronize-acknowledge (SYN-ACK) packet, then a reset packet is sent to the target to drop the connection request. The target responds with a reset (RST) packet, if the port is closed. SYN scan is the most popular scan, because it's quite fast, effective and reduces the chances of being detected.
</em>
</details>

<br>

<details>
<summary><strong>What are the differences between TCP, UDP and stealth scans?</strong></summary>

<em>TCP scan tries to establish a full connection and then analyzes the response. This method is used when the user doesn't have raw packet privileges.

Stealth scans send raw TCP packets to the target system and don't complete the TCP connection, which makes them more stealthy. This is the better method, if a user is able to send raw packets.

UDP scan is a connectionless method and sends UDP packets to the targeted ports. It's very rare for open and filtered ports to send any response.
</em>
</details>