# update_allow_list.py
script d'automatisation de la liste d'autorisations (IP Allow List)
# Python Algorithm for Access Control Updates

## Project Overview
This project was developed as part of the **Google Cybersecurity Professional Certificate**. The goal was to create a Python algorithm to automate the process of updating an "allow list" of IP addresses authorized to access restricted content within a healthcare organization's network.

## Scenario
As a security analyst, I was tasked with regularly removing specific IP addresses from a restricted access list. This task ensures that former employees or unauthorized devices can no longer access sensitive internal data, maintaining the organization's security posture.

## Technical Skills Demonstrated
* **File Handling:** Opening, reading, and overwriting text files in Python.
* **Data Parsing:** Converting strings into lists and back for efficient processing.
* **Control Flow:** Implementing `for` loops and `if` statements to filter data.
* **Best Practices:** Using the `with` statement for secure and efficient file management.

## How it Works
1. **Open the File:** The script opens `allow_list.txt` using the `with` statement in read mode.
2. **Read & Split:** The content is read as a string and converted into a list using `.split()` for easy iteration.
3. **Filter Data:** The script iterates through a `remove_list`. If an IP address is found in the `allow_list`, it is removed using the `.remove()` method.
4. **Update the File:** The updated list is converted back into a string with newline characters and rewritten to the original file, ensuring the access list is current.

## Files in this Repository
* `update_allow_list.py`: The main Python script containing the algorithm.
* `allow_list.txt`: A sample text file representing the authorized IP addresses.

---
*Note: This project demonstrates my ability to use Python for security automation and operational efficiency.*
