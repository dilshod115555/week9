def parse_config(config_string, required_settings):
    if not config_string.endswith(">"):
      
        return "Error: Incomplete configuration."

    

    cleaned = config_string[:-1]
    pairs = cleaned.split("--")
    keys = []
    values = []

    for pair in pairs:
    

        parts = pair.split("::")

    
        if len(parts) == 2:

        
            keys.append(parts[0])
            values.append(parts[1])
    missing = []
    for req in required_settings:
        if req not in keys:
            missing.append(req)

    if missing:
        return f"Error: Missing settings: {missing}"
    result = []
    for req in required_settings:
        index = keys.index(req)
        result.append(values[index])

    return result




conf1 = "SSID::GuestNet--PASS::Secret123--IP::DHCP>"
req1 = ["SSID", "PASS", "IP"]
print(parse_config(conf1, req1))

conf2 = "SSID::HomeWifi--CHANNEL::6>"
req2 = ["SSID", "PASS"]
print(parse_config(conf2, req2))

conf3 = "SSID::Office--PASS::Admin"
req3 = ["SSID"]
print(parse_config(conf3, req3))

conf4 = "TIMEOUT::30--PORT::8080--HOST::Localhost>"
req4 = ["HOST", "PORT", "TIMEOUT"]
print(parse_config(conf4, req4))
