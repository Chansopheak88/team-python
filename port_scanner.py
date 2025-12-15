import socket           #create connections to check if port is open
import threading            #provide locking to avoid print conflicts
from datetime import datetime       #add timestamps in report
from concurrent.futures import ThreadPoolExecutor       #mange multipe tread efficiently
from file_handler import FileHandler

class PortScanner:
    def __init__(self, target, max_port=1024):
        self.target=target      #ip to scan
        self.max_port=max_port      #how many ports to scan
        self.open_port = []         #list to store result
        self.lock = threading.Lock()            #keep clean printing/output when using many thread(wjen 100 thr print at same time,text can be overlap)


    def scan_port(self, port):
        try:
            sock=socket.socket(socket.AF_INET,socket.SOCK_STREAM)       #create TCP scoket
            sock.settimeout(1)                                          #set timeout to 1 sec
            result=sock.connect_ex((self.target,port))                  #connect_ex()attemps connection, return 0 if port open,return error code if port close

            if result==0:
                service=self.get_service_name(port)             #get service name like (HTTP,FTP,SSH,ETC.)
                with self.lock:     #use lockk for safe printing
                    print(f"[+] Port {port} OPEN ({service})")
                    self.open_port.append((port,service))           #save result to open_ports list
            sock.close()
        except socket.error:
            pass  # Port closed/filtered
        except Exception as e:
            with self.lock:
                print(f"[!] Error scanning port {port}: {e}")
    
    def get_service_name(self,port):
        services={21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
            53: "DNS", 80: "HTTP", 110: "POP3", 143: "IMAP",
            443: "HTTPS", 3306: "MySQL", 8080: "HTTP-Proxy"}
        return services.get(port,"Unknown")     #return unknown if the service running on that port
    
    def scan(self):
        print(f"\n[*] scanning {self.target} (ports 1-{self.max_port}\n)")
        with ThreadPoolExecutor(max_workers=100) as executor:               #this line mean create a team up to 100 helpers each do one job at the same time so each helpers check on port at the same time
            executor.map(self.scan_port, range(1,self.max_port+1))          #for every num from port 1 to max tell helper to run scan_port ex:scan_port(1)....scan_port(max_port)
        print(f"\n[✓] Scan complete! Found {len(self.open_port)} open ports")
        
        FileHandler.save_scan_results(self.target, self.open_port)


if __name__ == "__main__":
    import sys
    
    # Check if arguments provided
    if len(sys.argv) >= 2:
        # Run with command-line arguments
        target = sys.argv[1]
        max_port = int(sys.argv[2]) if len(sys.argv) > 2 else 1024
    else:
        # Run interactively if no arguments
        print("="*50)
        print("         PORT SCANNER")
        print("="*50)
        target = input("\n[*] Enter target to scan: ")
        max_port = int(input("[*] Enter how many ports to scan: "))
    
    scanner = PortScanner(target, max_port)
    scanner.scan()