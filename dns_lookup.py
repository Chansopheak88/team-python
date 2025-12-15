import socket

def lookup(domain):
    print(f"\n[*] Performing DNS lookup for: {domain}\n")
    print("="*60)
    print(f"DNS lookup result: {domain}")
    print("="*60)

    results={}

    results['ip']=get_ip_add(domain)

    results['detailed']=get_detailed_inf(domain)
#get fully qualifieed domain name
    results['fqdn']=get_fqdn(domain)

    if results['ip']:
        results['reverse_dns']=get_reverse_dns(results['ip'])

    print("="*60)
    print("\nDNS lookup complete!\n")
    return results
#Function to get primary IP address
def get_ip_add(domain):
    try:
        print("\n[IP Address]")
        ip=socket.gethostbyname(domain)
        print(f" -> {ip}")
        return ip
    except socket.gaierror as e:
        print(f" -> Error: unable to resolve domain")
        return None
    except Exception as e:
        print(f" -> Error: {e}")
        return None
#Function to get detailed information
def get_detailed_inf(domain):
    try:
        print("\n[Detailed information]")
        hostname, aliases, ip_add=socket.gethostbyname_ex(domain)
        print(f" Hostname:{hostname}")
        if aliases:
            print(f" Aliases:")
            for alias in aliases:
                print(f" ->{alias}")
        else:
            print(f" Aliases:None")
        print(f"IP addresses: ")
        for ip in ip_add:
            print(f"->{ip}")
        return {
            'hostname': hostname,
            'aliases':aliases,
            'ip_addresses':ip_add
        }
    except socket.gaierror:
        print(f"Error: Unable to resolve domain")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None
    
def get_fqdn(domain):
    try:
        print("\n[Fully Qualified Domain Name (FQDN)]")
        fqdn=socket.getfqdn(domain)
        print(f"->{fqdn}")
        return fqdn
    except Exception as e:
        print(f"->Error: {e}")
        return None

def get_reverse_dns(ip_address):
    try:
        print("\n[Reverse DNS loolup]")
        hostname, aliases, ip_addresses=socket.gethostbyaddr(ip_address)
        print(f"IP: {ip_address}")
        print(f"Hostname:{hostname}")
        if aliases:
            print(f"  → Aliases:")
            for alias in aliases:
                print(f"{alias}")
        return hostname
    except socket.herror:
        print(f"  → No reverse DNS record found for {ip_address}")
        return None
    except Exception as e:
        print(f"  → Error: {e}")
        return None

#to check if domain is reachable
def check_reachability(domain, port=80):
    #check if domain is reachable on a specific port
    try:
        print(f"\n[checking reachability on Port {port}]")
        sock=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(3)
        result=sock.connect_ex((domain, port))
        sock.close()
        if result==0:
            print(f"{domain}:{port} is reachable")
            return True
        else:
            print(f"{domain}:{port} is not reachable")
            return False
    except Exception as e:
        print(f"error: {e}")
        return False
    
def lookup_multiple(domains):
    print(f"[*] Looking up {len(domains)} domains...\n")
    results={}
    for domain in domains:
        domain=domain.strip()
        results[domain]=lookup(domain)

    print(f"\nAll DNS lookups completed\n")
    return results

def quick_lookup(domain):
    try:
        ip=socket.gethostbyname(domain)
        print(f"[*] {domain} ->{ip}")
        return ip
    except Exception as e:
        print(f"[!] error: {e}")
        return None
    
def main():
    print("="*60)
    print("DNS Lookup Tool")
    print("="*60)
    print("It can lookup IP addresses but not MX, NS, or TXT records")

    domains=input("[*] Enter domain(s) to lookup (seperate by','): ")
    if ',' in domains:
        domain_list=domains.split(',')
        lookup_multiple(domain_list)
    else:
        lookup(domains.strip())

if __name__=="__main__":
    main()