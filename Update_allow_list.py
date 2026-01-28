# Assign `import_file` to the name of the file
import_file = "allow_list.txt"

# Assign `remove_list` to the list of IP addresses to be removed
remove_list = ["192.168.97.225", "192.168.158.170", "192.168.201.40", "192.168.58.57"]

# Open the file and read the initial contents
with open(import_file, "r") as file:
    ip_addresses = file.read()

# Convert the string into a list
ip_addresses = ip_addresses.split()

# Iterate through the allow list to remove unauthorized IPs
for element in ip_addresses:
    if element in remove_list:
        ip_addresses.remove(element)

# Convert back to string and update the file
ip_addresses = "\n".join(ip_addresses)
with open(import_file, "w") as file:
    file.write(ip_addresses)
