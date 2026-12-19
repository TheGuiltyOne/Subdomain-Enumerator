<div align="center">

# Subdomain Enumerator

**Fast, lightweight subdomain discovery CLI for authorized reconnaissance**

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey?style=for-the-badge)](#)

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Output](#-output) • [Wordlists](#-wordlists)

</div>

---

## 📖 About

**Subdomain Enumerator** finds subdomains using DNS brute-forcing, Certificate Transparency logs (`crt.sh`) and HTTP/HTTPS verification. Built for penetration testers and bug bounty hunters who want a fast, clean CLI with readable output.

![Screenshot](assets/screenshot.png)

---

## ✨ Features

- 🔎 **DNS brute-forcing** — custom wordlists with multi-threading
- 📜 **Certificate Transparency** — automatic lookup via `crt.sh`
- 🌀 **Wildcard detection** — filters false positives from wildcard DNS
- ⚡ **Fast & concurrent** — configurable thread pool
- 🎨 **Color-coded output** — instant visual overview of HTTP status codes
- 📄 **Clean output** — save confirmed subdomains, one per line
- 🔁 **Deduplication** — normalizes domains to lowercase

---

## 🚀 Installation

```bash
git clone https://github.com/TheGuiltyOne/Subdomain-Enumerator.git
cd Subdomain-Enumerator
pip install -r requirements.txt
```

**Requirements:** Python 3.8+ (`requests`)

---

## 💻 Usage

```bash
python subenum.py -d example.com -w wordlists/sub.txt
```

### Options

| Flag | Description | Default |
|------|-------------|---------|
| `-d, --domain` | Target domain (required) | — |
| `-w, --wordlist` | Path to wordlist (required) | — |
| `-o, --output` | Save results to file | none |
| `-t, --threads` | Number of concurrent threads | `30` |

### Examples

```bash
# Basic scan
python subenum.py -d example.com -w wordlists/sub.txt

# Save results to file
python subenum.py -d example.com -w wordlists/sub.txt -o results.txt

# Faster scan with 50 threads
python subenum.py -d example.com -w wordlists/sub.txt -t 50
```

---

## 🎨 Output

Console output is color-coded by HTTP status:

| Color | Status | Meaning |
|-------|--------|---------|
| 🟢 Green | `200–299` | OK |
| 🟡 Yellow | `300–399` | Redirect |
| 🔴 Red | `400–499` | Client error |
| 🟣 Magenta | `500–599` | Server error |
| 🔵 Cyan | `DNS` | DNS record found (no web server) |

Example:

```text
[*] Starting enumeration for: example.com
[*] Querying crt.sh...
[*] crt.sh returned 12 candidates
[*] Testing 220 candidates with 30 threads...

www.example.com - 200
api.example.com - 301
dev.example.com - 403
mail.example.com - DNS

[+] Total: 4
[+] Saved 4 subdomains to results.txt
```

The `-o` file contains only subdomains, one per line.

---

## 🧠 How It Works

1. **Wildcard check** — probes a random subdomain to detect wildcard DNS
2. **CT log lookup** — queries `crt.sh` for known certificates
3. **Wordlist brute-force** — resolves and verifies candidates concurrently
4. **HTTP/HTTPS probe** — checks status codes and filters out wildcard IPs
5. **Deduplicate & output** — saves clean results

---

## 📚 Wordlists

The tool requires a wordlist. Recommended sources:

- [SecLists — Subdomains](https://github.com/danielmiessler/SecLists/tree/master/Discovery/DNS)
- [Assetnote Wordlists](https://wordlists.assetnote.io/)
- [Subdomains Top 1M — Jason Haddix](https://gist.github.com/jhaddix/86a06c5dc309d08580a018c66354a056)
- [n0kovo Subdomains](https://github.com/n0kovo/n0kovo_subdomains)

Place your wordlist in `wordlists/` (e.g. `wordlists/sub.txt`) and pass the path with `-w`.

---

## 📁 Project Structure

```text
Subdomain-Enumerator/
├── assets/
│   └── screenshot.png
├── wordlists/
│   └── sub.txt
├── subenum.py
├── requirements.txt
├── LICENSE
└── README.md
```

---

## ⚠️ Disclaimer

> This tool is intended for **authorized security testing only**.
> Only use it on domains you own or have explicit written permission to test.
> Unauthorized scanning may be illegal.

---

## 📄 License

MIT — see [LICENSE](LICENSE).

<div align="center">
Made by <a href="https://github.com/TheGuiltyOne">TheGuiltyOne</a>
</div>