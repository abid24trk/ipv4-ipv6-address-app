
from ip_validation import validate_ip

address = input("Enter an IPv4 or IPv6 address: ")

result = validate_ip(address)

print(result)
