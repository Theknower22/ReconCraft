#!/usr/bin/env python3
# ReconCraft - Automated Reconnaissance Framework
# Author: GhpstReaper
# License: MIT
# GitHub: https://github.com/YOUR_USERNAME/ReconCraft

import os
import subprocess
import argparse
from datetime import datetime

# === Helper Functions ===
def run_command(cmd):
    print(f"[+] Running: {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout

def write_output(file, data):
    with open(file, 'w') as f:
        f.write(data)

def timestamp():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

# === Recon Modules ===
def subdomain_enum(domain):
    print("[*] Starting Subdomain Enumeration...")
    output = run_command(f"subfinder -d {domain} -silent")
    write_output(f"output/{domain}_subdomains.txt", output)
    return output.splitlines()

def port_scan(domain):
    print("[*] Starting Port Scan (Masscan + Nmap)...")
    masscan_output = run_command(f"masscan {domain} -p1-65535 --rate 1000")
    nmap_output = run_command(f"nmap -sV -T4 -Pn {domain}")
    write_output(f"output/{domain}_nmap.txt", nmap_output)
    return nmap_output

def osint(domain):
    print("[*] Starting OSINT Collection...")
    email_enum = run_command(f"theHarvester -d {domain} -b all")
    write_output(f"output/{domain}_osint.txt", email_enum)
    return email_enum

# === AI Analysis Stub ===
def ai_analyze(data):
    print("[*] Performing AI-based analysis...")
    insights = []
    if "Jenkins" in data:
        insights.append("[!] Jenkins detected — possible RCE via script console or known CVEs.")
    if "ftp" in data.lower():
        insights.append("[!] FTP service detected — check for anonymous login.")
    if "Apache" in data:
        insights.append("[!] Apache service detected — enumerate default files and CVEs.")
    return insights

# === Main ===
def main():
    parser = argparse.ArgumentParser(description="ReconCraft - Automated Recon Tool")
    parser.add_argument("--domain", required=True, help="Target domain")
    parser.add_argument("--fullscan", action="store_true", help="Run full recon (subs, ports, OSINT)")
    parser.add_argument("--ai-analyze", action="store_true", help="Run AI-assisted result analysis")
    args = parser.parse_args()

    domain = args.domain
    os.makedirs("output", exist_ok=True)

    all_data = ""
    if args.fullscan:
        subs = subdomain_enum(domain)
        ports = port_scan(domain)
        osint_data = osint(domain)
        all_data = "\n".join(subs) + "\n" + ports + "\n" + osint_data

    if args.ai_analyze and all_data:
        insights = ai_analyze(all_data)
        print("\n=== AI Analysis ===")
        for insight in insights:
            print(insight)
        write_output(f"output/{domain}_ai_analysis.txt", "\n".join(insights))

if __name__ == "__main__":
    main()
