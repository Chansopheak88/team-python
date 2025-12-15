from port_scanner import PortScanner
import whois_module
import dns_lookup
from http_banner import HTTPHeaderGrabber

def show_menu():
    #display menu
    print("\n"+"="*50)
    print("       NETWORK RECONNAISSANCE TOOL")
    print("="*50)
    print("\n[1] Port Scanner")
    print("[2] WHOIS Lookup")
    print("[3] DNS Lookup")
    print("[4] HTTP/HTTPS Banner Grabber")
    print("[5] Exit")
    print("\n" + "="*50)

def port_scan_option():
    targets = input("\n[*] Enter target(s) to scan (separate by ','): ")
    ports = int(input("[*] Enter how many ports you want to scan: "))
    
    if ',' in targets:
        print("[*] Scanning multiple targets...")
        for target in targets.split(','):
            target = target.strip()
            # Create a PortScanner object for each target
            scanner = PortScanner(target, ports)
            scanner.scan()
    else:
        # Create a single PortScanner object
        scanner = PortScanner(targets.strip(), ports)
        scanner.scan()

def whois_option():
    domains = input("\n[*] Enter domain(s) to lookup (separate by ','): ")
    
    if ',' in domains:
        domain_list = domains.split(',')
        whois_module.lookup_multiple(domain_list)
    else:
        whois_module.lookup(domains.strip())

def dns_option():
    domains = input("\n[*] Enter domain(s) to lookup (separate by ','): ")
    if ',' in domains:
        domain_list = domains.split(',')
        dns_lookup.lookup_multiple(domain_list)
    else:
        dns_lookup.lookup(domains.strip())
def banner_grabber_option():
    target=input("\n[*]Enter target (IP or domain): ")
    port=int(input("[*] Enter target(80/443/8080/8443): "))
    print(f"\n[*]Grabbing HTTP headers from {target}:{port}...\n")
    print("="*60)

    grabber=HTTPHeaderGrabber(target)
    header=grabber.get_headers(port)
    print(header)
    print("="*60)
    print("\nDone!")
    
def main():
    while True:
        show_menu()
        try:
            choice=int(input("[*] Select an option: "))
            if choice==1:
                port_scan_option()
            elif choice==2:
                whois_option()
            elif choice==3:
                dns_option()
            elif choice==4:
                banner_grabber_option()
            elif choice==5:
                print("\n[*] Exiting...Goodbye!")
                break
            else:
                print("\n[!] Invalid option. Please try again")
            
        except KeyboardInterrupt:
            print("\n\n[*] Interrupted by user. Exiting...")
            break
        except ValueError:
            print("\n[*] Invalid input. Please enter a valid number")
        except Exception as e:
            print(f"\n[!] An error occurred: {e}")
            print("[!] Please try again")
if __name__=="__main__":
    main()