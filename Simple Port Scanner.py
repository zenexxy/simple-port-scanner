"""Simple threaded TCP port scanner.

Usage: python simple_scan.py <host> [start_port] [end_port]
Only scan hosts you own or have permission to test.
"""
import socket
import sys
from concurrent.futures import ThreadPoolExecutor


def scan(host, port, timeout=0.5):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return port if s.connect_ex((host, port)) == 0 else None


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    host = socket.gethostbyname(sys.argv[1])
    start = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    end = int(sys.argv[3]) if len(sys.argv) > 3 else 1024

    print(f"Scanning {host} ports {start}-{end}...")
    with ThreadPoolExecutor(max_workers=200) as pool:
        results = pool.map(lambda p: scan(host, p), range(start, end + 1))

    open_ports = [p for p in results if p]
    for p in open_ports:
        try:
            name = socket.getservbyport(p)
        except OSError:
            name = "unknown"
        print(f"  {p}/tcp open  {name}")
    print(f"Done. {len(open_ports)} open port(s).")


if __name__ == "__main__":
    main()