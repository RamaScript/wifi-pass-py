import subprocess
import re

# Run the command to get the WiFi profiles
command = "netsh wlan show profiles"
output = subprocess.check_output(command, shell=True, encoding="utf-8")

# Extract the WiFi profile names
profile_names = re.findall(r"All User Profile\s+:\s(.*)", output)

# Iterate over each profile and get the password
for profile_name in profile_names:
    # Get the profile details
    profile_details_command = f"netsh wlan show profile name=\"{profile_name}\" key=clear"
    profile_details_output = subprocess.check_output(profile_details_command, shell=True, encoding="utf-8")
    
    # Extract the password
    password_match = re.search(r"Key Content\s+:\s(.*)", profile_details_output)
    if password_match:
        password = password_match.group(1)
        print(f"WiFi Profile: {profile_name}")
        print(f"Password: {password}")
    else:
        print(f"WiFi Profile: {profile_name}")
        print("Password: None")