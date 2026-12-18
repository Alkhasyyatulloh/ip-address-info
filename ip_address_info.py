import argparse, ipaddress
def ip_info(value):
    if "/" in value:
        net = ipaddress.ip_network(value, strict=False)
        return {"type": "network", "version": net.version, "network": str(net),
                "broadcast": str(net.broadcast_address), "total_addresses": net.num_addresses,
                "usable_hosts": max(net.num_addresses - 2, 0) if net.version == 4 else net.num_addresses,
                "is_private": net.is_private}
    ip = ipaddress.ip_address(value)
    return {"type": "address", "version": ip.version, "address": str(ip),
            "is_private": ip.is_private, "is_loopback": ip.is_loopback,
            "is_reserved": ip.is_reserved, "is_multicast": ip.is_multicast}
def main(argv=None):
    p = argparse.ArgumentParser(description="Inspect IP address or CIDR")
    p.add_argument("value"); a = p.parse_args(argv)
    for k, v in ip_info(a.value).items(): print(f"{k}: {v}")
    return 0
if __name__ == "__main__": raise SystemExit(main())
