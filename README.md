# Subdomain Enumerator

Fast, lightweight subdomain discovery tool for authorized reconnaissance.

![Subdomain Enumerator](assets/screenshot.png)

## Features

- DNS brute-forcing with custom wordlists
- Certificate Transparency log lookup via crt.sh
- Wildcard DNS detection
- Multi-threaded scanning
- Color-coded HTTP status output
- Clean subdomain-only output file

## Installation

git clone https://github.com/TheGuiltyOne/Subdomain-Enumerator.git
cd Subdomain-Enumerator
pip install -r requirements.txt

Requires Python 3.8+.

## Usage

python subenum.py -d example.com -w wordlists/sub.txt

### Options

| Flag | Description | Default |
|------|-------------|---------|
| -d, --domain | Target domain (required) | — |
| -w, --wordlist | Path to wordlist (required) | — |
| -o, --output | Output file | none |
| -t, --threads | Number of threads | 30 |

### Examples

# Basic scan
python subenum.py -d example.com -w wordlists/sub.txt

# Save results to file
python subenum.py -d example.com -w wordlists/sub.txt -o results.txt

# Faster scan
python subenum.py -d example.com -w wordlists/sub.txt -t 50

## Output

Console output is color-coded by HTTP status:

- Green: 200-299 (OK)
- Yellow: 300-399 (Redirect)
- Red: 400-499 (Client error)
- Magenta: 500-599 (Server error)
- Cyan: DNS (DNS only, no webserver)

Example:

www.example.com - 200
api.example.com - 301
dev.example.com - 403
mail.example.com - DNS

The -o file contains only subdomains, one per line.

## Wordlists

The tool requires a wordlist. Recommended sources:

- SecLists — Subdomains: https://github.com/danielmiessler/SecLists/tree/master/Discovery/DNS
- Assetnote Wordlists: https://wordlists.assetnote.io/
- Subdomains Top 1M (Jason Haddix): https://gist.github.com/jhaddix/86a06c5dc309d08580a018c66354a056
- n0kovo Subdomains: https://github.com/n0kovo/n0kovo_subdomains

Place your wordlist in wordlists/ and pass the path with -w.

## Disclaimer

This tool is intended for authorized security testing only. Only use it on domains you own or have explicit written permission to test. Unauthorized scanning may be illegal.

## License

MIT — see LICENSE.