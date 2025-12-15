import whois
from datetime import datetime
def lookup(domain):
    try:
        print(f"\n[*] Looking up information for {domain}...")
        #perform whois lookup
        w=whois.whois(domain)
        #display results
        print(f"\n{'='*50}")
        print(f"WHOIS information for: {domain}")
        print(f"{'='*50}")
        #domain name
        if w.domain_name:
            if isinstance(w.domain_name,list):
                print(f"Domain name: {w.domain_name[0]}")
            else:
                print(f"Domain name: {w.domain_name}")  #WHOIS LIBRARY is unpredictable sometimes w.domain will return ex:"google.com"  or ["google.com", "GOOGLE.COM"]
                #so this condition will take the first item if it's a list,print directly if it's just one value

        #registr
        if w.registar:
            print(f"Registar: {w.registar}")
        #creation date
        if w.creation_date:
            if isinstance(w.creation_date,list):
                print(f"Create: {w.creation_date[0]}")
            else:

                print(f"Created: {w.creation_date}")
        #expiration date 
        if w.expiration_date:
            if isinstance(w.expiration_date,list):
                print(f"Expires: {w.expiration_date[0]}")
            else:
                print(f"Expires: {w.expiration_date}")
        #update date
        if w.updated_date:
            if isinstance(w.updated_date, list):
                print(f"Updated: {w.updated_date[0]}")
            else:
                print(f"Updated: {w.updated_date}")

        #Name servers
        if w.name_servers:
            print(f"Name servers:")
            if isinstance(w.name_servers,list):
                for ns in w.name_servers:
                    print(f" - {ns}")
            else:
                print(f" - {w.name_servers}")
        #Status
        if w.status:
            print(f"Status:")
            if isinstance(w.status, list):
                for status in w.status:
                    print(f" - {status}")
            else:
                print(f"- {w.status}")
        #emails
        if w.emails:
            print(f"emails:")
            if isinstance(w.emails, list):
                for email in w.emails:
                    print(f"- {email}")
            else:
                print(f" -{w.emails}")

        print(f"{'='*50}\n")
        print("[✓] WHOIS lookup completed successfully!\n")
        return w
    except Exception as e:
        print(f"\n[!] Error: unable to retrieve WHOIS information")
        return None
    
def lookup_multiple(domains):
    print(f"\n[*] Looking up {len(domains)} domain(s)...\n")
    results={}
    for domain in domains:
        result=lookup(domain.strip())
        results[domain.strip()]=result
    print(f"[✓] All lookups completed!\n")
    return results

def main():
    print("="*50)
    print("         WHOIS LOOKUP TOOL")
    print("="*50)
    domains = input("\n[*] Enter domain(s) to lookup (separate by ','): ")
    if ',' in domains:
        domain_list = domains.split(',')
        lookup_multiple(domain_list)
    else:
        lookup(domains.strip())

if __name__ == "__main__":
    main()