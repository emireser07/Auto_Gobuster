#!/usr/bin/env python3
import subprocess
import sys


def run_gobuster(target_url, wordlist, extensions):
    """Constructs and executes the Gobuster command, streaming output to the terminal."""
    command = [
        "gobuster", "dir",
        "-u", target_url,
        "-w", wordlist,
        "-x", extensions
    ]

    print(f"\n[*] Executing: {' '.join(command)}\n" + "-" * 60)

    try:
        subprocess.run(command, check=True)
    except subprocess.CalledProcessError:
        print("\n[-] An error occurred during the scan or the process was interrupted.")
    except FileNotFoundError:
        print("\n[-] Error: 'gobuster' command not found. Please ensure it is installed and in your system PATH.")
        sys.exit(1)


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 auto_gobuster.py <http://site.com>")
        sys.exit(1)

    target_url = sys.argv[1]

    if not target_url.startswith(("http://", "https://")):
        target_url = f"http://{target_url}"

    extensions = "php,txt,bak,old,zip,html,py,json,xml"

    wordlist_1 = "/usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt"
    print("\n[+] STAGE 1: Medium Wordlist Scan Initiated...")
    run_gobuster(target_url, wordlist_1, extensions)

    wordlist_2 = "/usr/share/wordlists/dirb/big.txt"
    print("\n[+] STAGE 2: Big Wordlist Scan Initiated...")
    run_gobuster(target_url, wordlist_2, extensions)

    print("\n[+] All scans completed successfully!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[!] Process manually interrupted by user (Ctrl+C). Exiting...")
        sys.exit(0)