"""
Shared sanitization utilities for safe file path construction.
"""

import re
from pathlib import Path
from urllib.parse import urlparse
import ipaddress
import socket


def sanitize_name(name: str) -> str:
    """Sanitize a name for safe use in file/directory paths.

    Strips all characters except alphanumeric, underscore, and hyphen.
    Raises ValueError if the result is empty or a path traversal attempt.
    """
    safe = re.sub(r'[^a-zA-Z0-9_\-]', '_', name.lower().strip())
    # Remove leading/trailing underscores and collapse multiples
    safe = re.sub(r'_+', '_', safe).strip('_')
    if not safe or safe in ('.', '..'):
        raise ValueError(f"Invalid name after sanitization: '{name}'")
    return safe


def safe_company_path(data_dir: Path, company_name: str) -> Path:
    """Build a safe file path for a company data file.

    Returns: Path like data/companies/stripe_data.json
    Raises: ValueError if company name is invalid.
    """
    safe_name = sanitize_name(company_name)
    file_path = (data_dir / f"{safe_name}_data.json").resolve()
    # Verify the resolved path is still under data_dir
    if not str(file_path).startswith(str(data_dir.resolve())):
        raise ValueError(f"Path traversal detected: '{company_name}'")
    return file_path


def safe_company_dir(data_dir: Path, company_name: str) -> Path:
    """Build a safe directory path for a company's reports.

    Returns: Path like data/companies/stripe/
    Raises: ValueError if company name is invalid.
    """
    safe_name = sanitize_name(company_name)
    dir_path = (data_dir / safe_name).resolve()
    if not str(dir_path).startswith(str(data_dir.resolve())):
        raise ValueError(f"Path traversal detected: '{company_name}'")
    return dir_path


# --- URL validation ---

# Private/internal IP ranges that should never be scraped
_BLOCKED_NETWORKS = [
    ipaddress.ip_network('127.0.0.0/8'),       # Loopback
    ipaddress.ip_network('10.0.0.0/8'),         # RFC 1918
    ipaddress.ip_network('172.16.0.0/12'),      # RFC 1918
    ipaddress.ip_network('192.168.0.0/16'),     # RFC 1918
    ipaddress.ip_network('169.254.0.0/16'),     # Link-local / cloud metadata
    ipaddress.ip_network('::1/128'),            # IPv6 loopback
    ipaddress.ip_network('fc00::/7'),           # IPv6 private
    ipaddress.ip_network('fe80::/10'),          # IPv6 link-local
]


def validate_url(url: str) -> str:
    """Validate and normalize a URL for scraping.

    - Ensures http:// or https:// scheme
    - Blocks private/internal IP addresses (SSRF protection)
    - Returns the validated URL

    Raises: ValueError if URL is unsafe.
    """
    if not url:
        raise ValueError("URL cannot be empty")

    # Normalize scheme
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url

    parsed = urlparse(url)

    # Only allow http/https
    if parsed.scheme not in ('http', 'https'):
        raise ValueError(f"Unsupported URL scheme: {parsed.scheme}")

    if not parsed.hostname:
        raise ValueError(f"Invalid URL: no hostname found in '{url}'")

    # Resolve hostname to IP and check against blocklist
    try:
        ip_str = socket.gethostbyname(parsed.hostname)
        ip = ipaddress.ip_address(ip_str)
        for network in _BLOCKED_NETWORKS:
            if ip in network:
                raise ValueError(
                    f"URL resolves to blocked internal address {ip_str}: '{url}'"
                )
    except socket.gaierror:
        # DNS resolution failed — let the scraper handle the error naturally
        pass

    return url
