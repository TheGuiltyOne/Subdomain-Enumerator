#!/usr/bin/env python3
"""Subdomain enumerator for authorized reconnaissance."""

import argparse
import random
import socket
import string
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
RESET = "\033[0m"


def color_status(code):
    if code is None:
        return f"{CYAN}DNS{RESET}"
    if 200 <= code < 300:
        return f"{GREEN}{code}{RESET}"
    if 300 <= code < 400:
        return f"{YELLOW}{code}{RESET}"
    if 400 <= code < 500:
        return f"{RED}{code}{RESET}"
    if 500 <= code < 600:
        return f"{MAGENTA}{code}{RESET}"
    return str(code)


def load_wordlist(path):
    try:
        with open(path) as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"[-] Wordlist not found: {path}")
        return []


def detect_wildcard(domain):
    rand = "".join(random.choices(string.ascii_lowercase, k=12))
    try:
        return socket.gethostbyname(f"{rand}.{domain}")
    except socket.gaierror:
        return None


def check_subdomain(subdomain, wildcard_ip):
    try:
        ip = socket.gethostbyname(subdomain)
    except socket.gaierror:
        return None

    if wildcard_ip and ip == wildcard_ip:
        return None

    for scheme in ("http", "https"):
        try:
            r = requests.get(
                f"{scheme}://{subdomain}",
                timeout=3,
                allow_redirects=False,
            )
            if r.status_code < 500:
                return {"subdomain": subdomain, "status": r.status_code}
        except requests.RequestException:
            continue

    return {"subdomain": subdomain, "status": None}


def crt_sh(domain):
    try:
        r = requests.get(
            f"https://crt.sh/?q=%25.{domain}&output=json",
            timeout=15,
        )
        if r.status_code == 200:
            names = set()
            for entry in r.json():
                for name in entry.get("name_value", "").split("\n"):
                    name = name.strip().lower().lstrip("*.")
                    if name.endswith(domain):
                        names.add(name)
            return names
    except Exception:
        pass
    return set()


def enumerate_subdomains(domain, wordlist_path, threads):
    wildcard = detect_wildcard(domain)
    if wildcard:
        print(f"[!] Wildcard DNS detected ({wildcard}) — filtering")

    print("[*] Querying crt.sh...")
    ct_names = crt_sh(domain)
    print(f"[*] crt.sh returned {len(ct_names)} candidates")

    prefixes = load_wordlist(wordlist_path)
    candidates = set(ct_names) | {f"{p}.{domain}" for p in prefixes}
    candidates.discard(domain)

    print(f"[*] Testing {len(candidates)} candidates with {threads} threads...")

    found = {}
    with ThreadPoolExecutor(max_workers=threads) as ex:
        futures = {ex.submit(check_subdomain, c, wildcard): c for c in candidates}
        for fut in as_completed(futures):
            result = fut.result()
            if result:
                found[result["subdomain"]] = result
                print(f"{result['subdomain']} - {color_status(result['status'])}")
    return found


def save_results(results, path):
    if not path:
        return
    with open(path, "w") as f:
        for sub in sorted(results):
            f.write(sub + "\n")
    print(f"[+] Saved {len(results)} subdomains to {path}")


def main():
    p = argparse.ArgumentParser(
        prog="subenum",
        description="Subdomain enumerator for authorized reconnaissance",
        epilog="Example: python subenum.py -d example.com -w wordlists/subdomains.txt",
    )
    p.add_argument("-d", "--domain", required=True, help="Target domain")
    p.add_argument("-w", "--wordlist", required=True, help="Path to wordlist")
    p.add_argument("-o", "--output", help="Output file")
    p.add_argument("-t", "--threads", type=int, default=30, help="Threads (default: 30)")
    args = p.parse_args()

    print(f"[*] Starting enumeration for: {args.domain}")
    results = enumerate_subdomains(args.domain, args.wordlist, args.threads)
    print(f"[+] Total: {len(results)}")
    save_results(results, args.output)


if __name__ == "__main__":
    main()