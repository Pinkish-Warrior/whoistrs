# readme-passive-osint

## What It Is

Passive is a command-line OSINT (open source intelligence) tool that Tania built in Python for the 01Founders cybersecurity track, working from a set brief and an audit it had to pass. Information gathering is the first and often the longest step of a penetration test, and the project's goal was to get comfortable with open-source investigative methods by building a passive reconnaissance tool.

Passive recognises four kinds of input and looks each one up using public sources only. Its code is public at github.com/Pinkish-Warrior/Passive. Tania built it on her own.

## What It Looks Up

Full name (-fn): searches public directories in France (Pages Blanches) and the UK (192.com electoral roll) and returns the names, addresses or areas, and phone numbers found. Both sites render results with JavaScript, so this module drives a headless Chromium browser with Playwright and parses the page with BeautifulSoup.

IP address (-ip): returns the internet service provider, city, country and coordinates for a public IP address using the free ip-api.com service. Before calling it, the tool uses Python's ipaddress module to recognise loopback, private, link-local, multicast and reserved addresses and reports them as such instead of sending a pointless request.

Username (-u): checks whether a username exists on seven platforms: GitHub, Reddit, Twitter/X, TikTok, Pinterest, Instagram and LinkedIn. Platforms that answer plain HTTP requests are checked in parallel with a thread pool; Reddit is checked through its public about.json endpoint; Twitter/X, Pinterest and Instagram need a real browser, so they are checked with Playwright in a separate process.

Phone number (-ph): a bonus feature that validates an international number and reports its type, country, location and carrier using the phonenumbers library, without any network request.

Each run saves its results to a new numbered file (result.txt, result2.txt and so on) so earlier results are never overwritten. No API keys are needed for any feature.

## Design Decisions

Each lookup lives in its own module (fullname, ip_lookup, username, phone) behind a small argparse entry point, so a new source can be added without touching the others.

Playwright is used only where a site cannot be read without JavaScript; everything else uses plain HTTP requests, which are faster and lighter.

## Security and Responsibility

Passive only reads information that is already public, and the README states that it is for educational use against targets the user has explicit permission to research. Tania also wrote the audit answers explaining each investigative method, and an audit script that checks the tool against the project's requirements.

## Summary

Passive shows Tania building practical reconnaissance tooling: clean input detection, a mix of plain HTTP and headless-browser scraping chosen per source, parallel checks, careful handling of reserved IP ranges, and an explicit statement of responsible use.
