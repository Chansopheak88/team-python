from datetime import datetime
import json
import os

class FileHandler:
    
    @staticmethod
    def save_scan_results(target, open_ports):
        try:
            # Create results directory if it doesn't exist
            if not os.path.exists('results'):
                os.makedirs('results')
            
            # Create filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"results/scan_{target.replace('.', '_')}_{timestamp}.txt"
            
            # Write results to file
            with open(filename, 'w') as f:
                f.write("="*50 + "\n")
                f.write(f"PORT SCAN RESULTS\n")
                f.write("="*50 + "\n")
                f.write(f"Target: {target}\n")
                f.write(f"Scan Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Open Ports Found: {len(open_ports)}\n")
                f.write("="*50 + "\n\n")
                
                if open_ports:
                    f.write("OPEN PORTS:\n")
                    f.write("-"*50 + "\n")
                    for port, service in open_ports:
                        f.write(f"Port {port:5d} - {service}\n")
                else:
                    f.write("No open ports found.\n")
                
                f.write("\n" + "="*50 + "\n")
            
            print(f"[✓] Results saved to: {filename}")
            return filename
            
        except Exception as e:
            print(f"[!] Error saving results: {e}")
            return None
    
    @staticmethod
    def save_scan_results_json(target, open_ports):
        try:
            # Create results directory if it doesn't exist
            if not os.path.exists('results'):
                os.makedirs('results')
            
            # Create filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"results/scan_{target.replace('.', '_')}_{timestamp}.json"
            
            # Prepare data
            data = {
                "target": target,
                "scan_date": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                "total_open_ports": len(open_ports),
                "open_ports": [
                    {"port": port, "service": service}
                    for port, service in open_ports
                ]
            }
            
            # Write to JSON file
            with open(filename, 'w') as f:
                json.dump(data, f, indent=4)
            
            print(f"[✓] JSON results saved to: {filename}")
            return filename
            
        except Exception as e:
            print(f"[!] Error saving JSON results: {e}")
            return None