#!/usr/bin/env python3
import ipaddress
import sys

def read_cidrs_from_file(path):
    cidrs = []
    with open(path, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            cidrs.append(line)
    return cidrs

def optimize_cidrs(cidrs):
    networks = []
    for c in cidrs:
        net = ipaddress.ip_network(c, strict=False)
        networks.append(net)
    optimized = ipaddress.collapse_addresses(networks)
    return list(optimized)

def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <cidr_file>", file=sys.stderr)
        sys.exit(1)

    filename = sys.argv[1]
    cidrs = read_cidrs_from_file(filename)
    optimized = optimize_cidrs(cidrs)

    for net in optimized:
        print(str(net))

if __name__ == "__main__":
    main()

