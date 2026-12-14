import ipaddress


def validate_ip(address):
    try:
        ip = ipaddress.ip_address(address)

        return {
            "valid": True,
            "address": str(ip),
            "version": ip.version,
            "type": (
                "Private" if ip.is_private
                else "Loopback" if ip.is_loopback
                else "Public"
            )
        }

    except ValueError:
        return {
            "valid": False,
            "address": address,
            "error": "Invalid IP address"
        }
