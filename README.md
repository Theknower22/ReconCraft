# ReconCraft 🛠️

**ReconCraft** is an advanced automated reconnaissance framework built for ethical hackers, red teamers, and CTF players.

It integrates powerful tools like `subfinder`, `masscan`, `nmap`, and `theHarvester`, and adds AI-powered analysis to identify potential attack surfaces faster.

Run a full recon in seconds with a single command.

---

## 🚀 Usage

### 📌 Basic Usage
Run full recon on a domain and perform AI-based analysis:

```bash
python3 reconcraft.py --domain target.com --fullscan --ai-analyze
```

This will:
- Enumerate subdomains using `subfinder`
- Scan open ports with `masscan` and `nmap`
- Collect OSINT with `theHarvester`
- Run simple AI analysis to highlight high-value targets (e.g. Jenkins, FTP)

---

### ⚙️ Available Options

| Option            | Description                                      |
|------------------|--------------------------------------------------|
| `--domain`        | (Required) The target domain to scan             |
| `--fullscan`      | Run subdomain enumeration, port scan, and OSINT |
| `--ai-analyze`    | Enable basic AI-driven result analysis           |

---

### 📂 Output Files

All results will be saved under the `output/` directory:
- `output/<domain>_subdomains.txt` → Subdomain results
- `output/<domain>_nmap.txt` → Nmap port scan
- `output/<domain>_osint.txt` → OSINT findings
- `output/<domain>_ai_analysis.txt` → AI-detected insights (optional)

---

### 🛠️ Install Dependencies (Kali)
You can install required tools manually:

```bash
sudo apt update
sudo apt install -y subfinder masscan nmap theharvester
```

Or just run the included installer:

```bash
./install.sh
```

---

### ✅ Example

```bash
python3 reconcraft.py --domain example.com --fullscan --ai-analyze
```

```
[*] Subdomain Enumeration...
[*] Port Scanning...
[*] Running OSINT...
[*] AI Analysis...
[!] Jenkins detected — possible RCE.
[!] FTP service detected — check for anonymous login.
```

---

## 📜 License

This tool is released under the MIT License — use it ethically and responsibly.
