# socmed-osint-tools

Passive, public-only social media profile OSINT lookup toolkit for Linux / Parrot OS.

Looks up a username across multiple social media platforms and reports which
public profiles exist. Does **not** authenticate, scrape private content, or
bypass any protections.

## Supported Platforms

Instagram, TikTok, Facebook, Pinterest, Twitter/X, GitHub, Reddit, YouTube,
Twitch, LinkedIn

## Installation on Parrot OS

```bash
# Clone the repo
git clone https://github.com/fajardoclark359-alt/socmed-osint-tools.git
cd socmed-osint-tools

# Run the install script (creates venv, installs deps, sets up CLI)
chmod +x install.sh
sudo ./install.sh
```

Or manually:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
# Look up a username across all platforms
socmed-osint jp.fabrigas

# Check specific platforms only
socmed-osint jp.fabrigas -p Instagram TikTok Facebook

# Save report to a file
socmed-osint jp.fabrigas -o report.txt

# List supported platforms
socmed-osint --list-platforms

# Adjust timeout and concurrency
socmed-osint jp.fabrigas -t 15 -w 12
```

## Example Output

```
============================================================
SOCIAL MEDIA OSINT LOOKUP RESULTS
============================================================

[+] Instagram            FOUND
    URL: https://www.instagram.com/jp.fabrigas/
    HTTP: 200

[-] TikTok               NOT FOUND / ERROR
    URL: https://www.tiktok.com/@jp.fabrigas
    HTTP: 404

...

------------------------------------------------------------
Profiles found: 4 / 10
============================================================
```

## Disclaimer

This tool is for authorized OSINT and security research only. Only target
accounts you own or have explicit written permission to investigate. Respect
platform terms of service and applicable laws.
