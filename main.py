import nmap
import socket
import ipaddress

def get_local_network():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try: # Identify my IP address
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
    finally:
        s.close()

    network = ipaddress.IPv4Interface(f"{local_ip}/24").network
    return str(network)# Identify IP range

def automated_scan(): # Added Interactive messages
    target_range = get_local_network()
    nm = nmap.PortScanner()
    
    print(f"Auto-detected network: {target_range}")
    print("Scanning... please wait.\n")
    
    nm.scan(hosts=target_range, arguments='-sn')

    print(f"{'IP Address':<16} | {'Device Name'}")
    print("-" * 40)

    #! Bug to FIX. All local devices named unknown
    for host in nm.all_hosts():
        name = nm[host].hostname() or "Unknown"
        print(f"{host:<16} | {name}") 

if __name__ == "__main__":
    automated_scan()
