#!/usr/bin/env python3
"""
cintel — Competitive Intelligence CLI

A harness for AI-powered terminals (Claude Code, Cursor, Codex).
The AI assistant invokes these commands; the analysis happens in the AI's own brain.
"""

import argparse
import asyncio
import json
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path

from competitive_intel.utils.sanitize import sanitize_name, safe_company_path, validate_url


def _check_crawl4ai():
    """Check if crawl4ai is installed. Exit with clear message if not."""
    try:
        import crawl4ai  # noqa: F401
    except ImportError:
        print("Error: crawl4ai is not installed.", file=sys.stderr)
        print("", file=sys.stderr)
        print("Scraping requires crawl4ai. Install it separately:", file=sys.stderr)
        print("  pip install 'competitive-intel-cli[scraping]'", file=sys.stderr)
        print("", file=sys.stderr)
        print("Note: crawl4ai pulls in litellm and ~30 transitive dependencies.", file=sys.stderr)
        print("Review the dependency chain before installing if supply chain", file=sys.stderr)
        print("security is a concern for your environment.", file=sys.stderr)
        sys.exit(1)


def get_data_dir():
    """Get the data directory, creating it if needed."""
    data_dir = Path("data/companies")
    data_dir.mkdir(parents=True, exist_ok=True)
    return data_dir


def get_skill_path():
    """Get the path to the bundled skill.md file."""
    return Path(__file__).parent / "data" / "skill.md"


def get_prompt_library_path():
    """Get the path to the bundled prompt library."""
    return Path(__file__).parent / "data" / "prompt_library.md"


# ── cintel init ──────────────────────────────────────────────

def cmd_init(args):
    """Initialize competitive intelligence workspace."""
    data_dir = get_data_dir()
    print(f"Initialized data directory: {data_dir.resolve()}")

    # Copy prompt library to local workspace
    prompts_dir = Path("prompts")
    prompts_dir.mkdir(exist_ok=True)
    src = get_prompt_library_path()
    dst = prompts_dir / "prompt_library.md"
    if src.exists() and not dst.exists():
        shutil.copy2(src, dst)
        print(f"Copied prompt library to: {dst}")

    print()
    print("Ready! Next steps:")
    print()
    print("  If using an AI terminal (Claude Code, Cursor, Codex):")
    print("    cintel skill --install        # auto-detect and install")
    print("    Then just say: 'do competitive intelligence on https://stripe.com'")
    print()
    print("  Or run commands directly:")
    print("    cintel scrape homepage Stripe https://stripe.com")
    print("    cintel scrape pricing Stripe https://stripe.com/pricing")
    print("    cintel scrape seo Stripe https://stripe.com")
    print("    cintel list")
    print("    cintel view Stripe")


# ── cintel scrape ────────────────────────────────────────────

def ensure_company_file(data_dir, company_name):
    """Create company data file if it doesn't exist."""
    company_file = safe_company_path(data_dir, company_name)
    if not company_file.exists():
        company_data = {
            "company_name": company_name,
            "created_at": datetime.now().isoformat(),
            "last_updated": None,
            "homepage": None,
            "features": {},
            "pricing_data": {},
            "seo_data": {},
            "analysis_results": {}
        }
        with open(company_file, 'w', encoding='utf-8') as f:
            json.dump(company_data, f, indent=2, ensure_ascii=False)
        print(f"Created company: {company_name}")
    return company_file


def cmd_scrape_homepage(args):
    """Scrape a company homepage."""
    _check_crawl4ai()
    from competitive_intel.scrapers.homepage_scraper import HomepageScraper

    url = validate_url(args.url)
    data_dir = get_data_dir()
    ensure_company_file(data_dir, args.company)

    scraper = HomepageScraper()
    scraper.data_dir = data_dir
    success = asyncio.run(scraper.scrape_and_save(args.company, url))

    if success:
        company_file = safe_company_path(data_dir, args.company)
        with open(company_file, 'r') as f:
            data = json.load(f)
        content = data.get('homepage', {}).get('content', '')
        print(f"\nData saved to: {company_file}")
        print(f"Content length: {len(content)} characters")
    sys.exit(0 if success else 1)


def cmd_scrape_sitemap(args):
    """Analyze sitemap and scrape pages."""
    _check_crawl4ai()
    from competitive_intel.scrapers.sitemap_analyzer import SitemapAnalyzer

    sitemap_url = validate_url(args.url)
    data_dir = get_data_dir()
    ensure_company_file(data_dir, args.company)

    keywords = args.keywords.split(',') if args.keywords else None
    category = args.category or "all"

    analyzer = SitemapAnalyzer()
    analyzer.data_dir = data_dir
    analyzer.scraper.data_dir = data_dir

    async def run():
        sitemap_content = analyzer.fetch_sitemap(sitemap_url)
        if not sitemap_content:
            return False
        all_urls = analyzer.parse_sitemap(sitemap_content)
        if not all_urls:
            print("No URLs found in sitemap")
            return False
        filtered = analyzer.filter_urls_by_keywords(all_urls, keywords) if keywords else all_urls
        if not filtered:
            print("No URLs match keywords")
            return False
        categories = analyzer.categorize_urls(filtered)
        print(f"\nURL categories found:")
        for cat, urls in categories.items():
            if urls:
                print(f"  {cat}: {len(urls)} URLs")
        if category == "all":
            urls_to_scrape = filtered
        elif category in categories:
            urls_to_scrape = categories[category]
        else:
            urls_to_scrape = filtered
        if not urls_to_scrape:
            return False
        print(f"\nScraping {len(urls_to_scrape)} URLs...")
        feature_data = await analyzer.scrape_feature_pages(args.company, urls_to_scrape)
        if feature_data:
            return analyzer.save_feature_data(args.company, feature_data)
        return False

    success = asyncio.run(run())
    if success:
        print(f"\nData saved to: {safe_company_path(data_dir, args.company)}")
    sys.exit(0 if success else 1)


def cmd_scrape_pricing(args):
    """Scrape pricing data."""
    _check_crawl4ai()
    from competitive_intel.scrapers.price_stock_scraper import PriceStockScraper

    url = validate_url(args.url)
    data_dir = get_data_dir()
    ensure_company_file(data_dir, args.company)

    scraper = PriceStockScraper()
    scraper.data_dir = data_dir
    success = asyncio.run(scraper.scrape_and_save_pricing(args.company, url))

    if success:
        print(f"\nData saved to: {safe_company_path(data_dir, args.company)}")
    sys.exit(0 if success else 1)


def cmd_scrape_seo(args):
    """Analyze SEO and meta tags."""
    _check_crawl4ai()
    from competitive_intel.scrapers.meta_seo_scraper import MetaSEOScraper

    url = validate_url(args.url)
    data_dir = get_data_dir()
    ensure_company_file(data_dir, args.company)

    scraper = MetaSEOScraper()
    scraper.data_dir = data_dir
    success = asyncio.run(scraper.scrape_and_save_seo(args.company, url))

    if success:
        print(f"\nData saved to: {safe_company_path(data_dir, args.company)}")
    sys.exit(0 if success else 1)


# ── cintel list / view ───────────────────────────────────────

def cmd_list(args):
    """List all tracked companies."""
    data_dir = get_data_dir()
    company_files = sorted(data_dir.glob("*_data.json"))

    if not company_files:
        print("No companies tracked yet.")
        print("Add one: cintel scrape homepage <company> <url>")
        return

    for f in company_files:
        try:
            with open(f, 'r') as fh:
                data = json.load(fh)
            name = data.get('company_name', f.stem)
            has_homepage = bool(data.get('homepage'))
            features = len(data.get('features', {}))
            has_pricing = bool(data.get('pricing_data'))
            has_seo = bool(data.get('seo_data'))
            parts = [name]
            if has_homepage:
                parts.append("homepage")
            if features:
                parts.append(f"{features} features")
            if has_pricing:
                parts.append("pricing")
            if has_seo:
                parts.append("seo")
            status = ", ".join(parts[1:]) if len(parts) > 1 else "no data yet"
            print(f"  {name} [{status}]")
        except Exception:
            print(f"  {f.stem} [error reading file]")


def cmd_view(args):
    """View company data as JSON."""
    data_dir = get_data_dir()
    try:
        company_file = safe_company_path(data_dir, args.company)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    if not company_file.exists():
        print(f"Company '{args.company}' not found. Run: cintel list")
        sys.exit(1)

    with open(company_file, 'r') as f:
        data = json.load(f)

    if args.section:
        section = data.get(args.section)
        if section is None:
            print(f"Section '{args.section}' not found.")
            print(f"Available: {', '.join(k for k in data.keys() if data[k])}")
            sys.exit(1)
        print(json.dumps(section, indent=2, ensure_ascii=False))
    else:
        # Print summary, not full dump
        print(f"Company: {data.get('company_name')}")
        print(f"Created: {data.get('created_at')}")
        print(f"Updated: {data.get('last_updated', 'never')}")
        print()
        if data.get('homepage'):
            content = data['homepage'].get('content', '')
            print(f"Homepage: {data['homepage'].get('url')} ({len(content)} chars)")
        if data.get('features'):
            print(f"Features: {len(data['features'])} pages scraped")
            for name, info in data['features'].items():
                print(f"  - {name}: {info.get('url', '?')}")
        if data.get('pricing_data'):
            print(f"Pricing: {len(data['pricing_data'])} pages scraped")
        if data.get('seo_data'):
            print(f"SEO: {len(data['seo_data'])} pages analyzed")
        if data.get('analysis_results'):
            print(f"Analyses: {', '.join(data['analysis_results'].keys())}")
        print(f"\nFull data: {company_file}")
        print("Read a section: cintel view <company> --section homepage")


# ── cintel skill ─────────────────────────────────────────────

def cmd_skill(args):
    """Print or install the AI skill file."""
    skill_path = get_skill_path()
    if not skill_path.exists():
        print("Error: skill.md not found in package data.", file=sys.stderr)
        sys.exit(1)

    skill_content = skill_path.read_text()

    if args.install:
        target = args.install.lower().replace('-', '').replace('_', '')
        _install_skill(target, skill_content)
    else:
        # Just print it — user can pipe it wherever they want
        print(skill_content)


def _install_skill(target, skill_content):
    """Install skill file for the specified AI terminal."""
    if target in ('claudecode', 'claude'):
        # Install as CLAUDE.md + slash commands
        claude_md = Path("CLAUDE.md")
        if claude_md.exists():
            existing = claude_md.read_text()
            if "cintel" in existing:
                print("CLAUDE.md already contains cintel instructions. Skipping.")
                return
            with open(claude_md, 'a') as f:
                f.write("\n\n" + skill_content)
            print(f"Appended cintel instructions to: {claude_md.resolve()}")
        else:
            with open(claude_md, 'w') as f:
                f.write(skill_content)
            print(f"Created: {claude_md.resolve()}")
        print("Claude Code will now know how to use cintel commands.")

    elif target in ('cursor',):
        rules_file = Path(".cursor/rules/competitive-intel.mdc")
        rules_file.parent.mkdir(parents=True, exist_ok=True)
        with open(rules_file, 'w') as f:
            f.write(skill_content)
        print(f"Created: {rules_file.resolve()}")
        print("Cursor will now know how to use cintel commands.")

    elif target in ('codex',):
        agents_file = Path("AGENTS.md")
        if agents_file.exists():
            existing = agents_file.read_text()
            if "cintel" in existing:
                print("AGENTS.md already contains cintel instructions. Skipping.")
                return
            with open(agents_file, 'a') as f:
                f.write("\n\n" + skill_content)
            print(f"Appended cintel instructions to: {agents_file.resolve()}")
        else:
            with open(agents_file, 'w') as f:
                f.write(skill_content)
            print(f"Created: {agents_file.resolve()}")
        print("Codex will now know how to use cintel commands.")

    else:
        # Auto-detect
        detected = _detect_terminal()
        if detected:
            print(f"Detected: {detected}")
            _install_skill(detected, skill_content)
        else:
            # Default: write CLAUDE.md (most common)
            print("No specific AI terminal detected. Installing as CLAUDE.md (works with Claude Code).")
            _install_skill("claude", skill_content)


def _detect_terminal():
    """Try to detect which AI terminal is being used."""
    if Path(".claude").is_dir() or os.environ.get("CLAUDE_CODE"):
        return "claude"
    if Path(".cursor").is_dir() or Path(".cursorrc").exists():
        return "cursor"
    if Path("AGENTS.md").exists() or os.environ.get("CODEX"):
        return "codex"
    return None


# ── main parser ──────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        prog="cintel",
        description="Competitive Intelligence CLI — a harness for AI-powered terminals",
        epilog="After install: cintel init && cintel skill --install"
    )
    parser.add_argument("--version", action="version", version="%(prog)s 1.0.0")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # cintel init
    p_init = subparsers.add_parser("init", help="Initialize workspace")
    p_init.set_defaults(func=cmd_init)

    # cintel scrape
    p_scrape = subparsers.add_parser("scrape", help="Scrape competitor data")
    scrape_sub = p_scrape.add_subparsers(dest="scrape_type", help="What to scrape")

    # cintel scrape homepage <company> <url>
    p_hp = scrape_sub.add_parser("homepage", help="Scrape a company homepage")
    p_hp.add_argument("company", help="Company name")
    p_hp.add_argument("url", help="Homepage URL")
    p_hp.set_defaults(func=cmd_scrape_homepage)

    # cintel scrape sitemap <company> <url>
    p_sm = scrape_sub.add_parser("sitemap", help="Analyze sitemap and scrape pages")
    p_sm.add_argument("company", help="Company name")
    p_sm.add_argument("url", help="Sitemap URL")
    p_sm.add_argument("--keywords", "-k", help="Comma-separated keywords to filter URLs")
    p_sm.add_argument("--category", "-c", default="all",
                       choices=["all", "features", "products", "pricing", "customers", "faq", "api", "documentation"],
                       help="URL category to scrape (default: all)")
    p_sm.set_defaults(func=cmd_scrape_sitemap)

    # cintel scrape pricing <company> <url>
    p_pr = scrape_sub.add_parser("pricing", help="Scrape pricing data")
    p_pr.add_argument("company", help="Company name")
    p_pr.add_argument("url", help="Pricing page URL")
    p_pr.set_defaults(func=cmd_scrape_pricing)

    # cintel scrape seo <company> <url>
    p_seo = scrape_sub.add_parser("seo", help="Analyze SEO and meta tags")
    p_seo.add_argument("company", help="Company name")
    p_seo.add_argument("url", help="Page URL")
    p_seo.set_defaults(func=cmd_scrape_seo)

    # cintel list
    p_list = subparsers.add_parser("list", help="List tracked companies")
    p_list.set_defaults(func=cmd_list)

    # cintel view <company>
    p_view = subparsers.add_parser("view", help="View company data")
    p_view.add_argument("company", help="Company name")
    p_view.add_argument("--section", "-s", help="Show specific section (homepage, features, pricing_data, seo_data)")
    p_view.set_defaults(func=cmd_view)

    # cintel skill
    p_skill = subparsers.add_parser("skill", help="Print or install the AI terminal skill file")
    p_skill.add_argument("--install", "-i", nargs="?", const="auto",
                          metavar="TARGET",
                          help="Install for: claude-code, cursor, codex, or auto-detect (default)")
    p_skill.set_defaults(func=cmd_skill)

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        return

    if args.command == "scrape" and not getattr(args, 'scrape_type', None):
        p_scrape.print_help()
        return

    try:
        args.func(args)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nCancelled.")
        sys.exit(130)


if __name__ == "__main__":
    main()
