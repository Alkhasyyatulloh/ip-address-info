# ip-address-info

Inspect an IP address or CIDR range: private/public, network, host count.

## Features
- IPv4 and IPv6 support via stdlib ipaddress
- Private/loopback/reserved classification
- CIDR network, broadcast, usable hosts
- No external dependencies

## Usage

```bash
python3 ip_address_info.py 192.168.1.0/24
python3 ip_address_info.py --help
```

## Tests

```bash
python3 -m unittest test_ip_address_info -v
```

## License

MIT
