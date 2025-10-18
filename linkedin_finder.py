#!/usr/bin/env python3
"""
LinkedIn Profile Finder
Uses Google Custom Search API or web scraping to find LinkedIn profiles
"""

import json
import re
import time
from urllib.parse import quote_plus


def extract_guest_name_and_company(title, description):
    """
    Extract guest name and company from video title and description

    Returns:
        tuple: (guest_name, company)
    """
    # Common patterns in podcast titles
    # Examples:
    # "How this PM uses AI | John Doe (Company)"
    # "AI workflows with Jane Smith (VP at Company)"

    # Try to extract name from parentheses pattern: "Name (Title at Company)"
    pattern1 = r'\|\s*([A-Z][a-zA-Z\s\.]+)\s*\('
    match1 = re.search(pattern1, title)

    if match1:
        guest_name = match1.group(1).strip()
    else:
        # Fallback: try to extract from description first line
        first_line = description.split('\n')[0] if description else ""
        # Pattern: "First Last is a/the Title at Company"
        pattern2 = r'^([A-Z][a-zA-Z]+\s+[A-Z][a-zA-Z]+)\s+is\s+'
        match2 = re.search(pattern2, first_line)
        guest_name = match2.group(1).strip() if match2 else None

    # Try to extract company
    company = None

    # Pattern: "(Title at Company)" or "(Company)"
    pattern_company = r'\((?:.*?at\s+)?([A-Z][a-zA-Z\s\.]+)\)'
    match_company = re.search(pattern_company, title)
    if match_company:
        company = match_company.group(1).strip()

    # Also check description for company mentions
    if not company and description:
        first_line = description.split('\n')[0]
        pattern_desc = r'at\s+([A-Z][a-zA-Z\s\.&]+?)(?:,|\.|$|\s+where)'
        match_desc = re.search(pattern_desc, first_line)
        if match_desc:
            company = match_desc.group(1).strip()

    return guest_name, company


def search_linkedin_google(name, company=None):
    """
    Use Google search (via googlesearch-python library) to find LinkedIn profile

    Args:
        name: Person's name
        company: Optional company name

    Returns:
        str: LinkedIn URL or None
    """
    try:
        from googlesearch import search
    except ImportError:
        print("googlesearch-python not installed. Installing...")
        import subprocess
        subprocess.run(["pip", "install", "googlesearch-python"], check=True)
        from googlesearch import search

    # Construct search query
    query = f"{name} LinkedIn"
    if company:
        query += f" {company}"

    try:
        # Search Google and look for linkedin.com/in/ URLs
        for result in search(query, num_results=5, sleep_interval=2):
            if 'linkedin.com/in/' in result:
                return result

        return None
    except Exception as e:
        print(f"  Error searching for {name}: {e}")
        return None


def find_linkedin_profiles(videos_file="channel_videos.json", output_file="guests_with_linkedin.json"):
    """
    Read video data and find LinkedIn profiles for each guest

    Args:
        videos_file: Input JSON file with video data
        output_file: Output JSON file with LinkedIn profiles added
    """
    print("Loading video data...")
    with open(videos_file, 'r', encoding='utf-8') as f:
        videos = json.load(f)

    print(f"\nFinding LinkedIn profiles for {len(videos)} guests...\n")

    enriched_data = []

    for i, video in enumerate(videos, 1):
        title = video.get('title', '')
        description = video.get('description', '')

        # Extract guest name and company
        guest_name, company = extract_guest_name_and_company(title, description)

        print(f"{i}/{len(videos)}: {title[:60]}...")

        if guest_name:
            print(f"  Guest: {guest_name}")
            if company:
                print(f"  Company: {company}")

            # Search for LinkedIn profile
            linkedin_url = search_linkedin_google(guest_name, company)

            if linkedin_url:
                print(f"  ✓ Found: {linkedin_url}")
            else:
                print(f"  ✗ Not found")

            video['guest_name'] = guest_name
            video['company'] = company
            video['linkedin_url'] = linkedin_url

            # Rate limiting to avoid getting blocked
            time.sleep(3)
        else:
            print(f"  Could not extract guest name")
            video['guest_name'] = None
            video['company'] = None
            video['linkedin_url'] = None

        enriched_data.append(video)
        print()

    # Save enriched data
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(enriched_data, f, indent=2, ensure_ascii=False)

    print(f"✓ Saved enriched data to: {output_file}")

    # Generate formatted text output
    generate_guest_list_with_linkedin(enriched_data)

    return enriched_data


def generate_guest_list_with_linkedin(videos, output_file="guests_with_linkedin.txt"):
    """
    Generate a formatted text file with guest information including LinkedIn
    """
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(f"Guest List with LinkedIn Profiles - Total Videos: {len(videos)}\n")
        f.write(f"{'='*80}\n\n")

        for i, video in enumerate(videos, 1):
            f.write(f"{i}. {video.get('title', 'N/A')}\n")
            f.write(f"   Date: {video.get('upload_date', 'N/A')}\n")

            if video.get('guest_name'):
                f.write(f"   Guest: {video['guest_name']}\n")

            if video.get('company'):
                f.write(f"   Company: {video['company']}\n")

            if video.get('linkedin_url'):
                f.write(f"   LinkedIn: {video['linkedin_url']}\n")
            else:
                f.write(f"   LinkedIn: Not found\n")

            f.write(f"   Video: {video.get('url', '')}\n")
            f.write(f"{'-'*80}\n\n")

    print(f"✓ Generated guest list with LinkedIn: {output_file}")


if __name__ == "__main__":
    find_linkedin_profiles()
