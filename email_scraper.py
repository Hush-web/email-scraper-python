import requests
from bs4 import BeautifulSoup
import re
import csv
from datetime import datetime
import time

def extract_emails(text):
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return list(set(re.findall(email_pattern, text)))

def scrape_single_url(url):
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        text = soup.get_text()
        return extract_emails(text)
    except Exception as e:
        print(f"Error: {e}")
        return []

def scrape_multiple_urls(input_file, output_file):
    with open(input_file, 'r') as f:
        urls = f.read().splitlines()
    
    all_emails = []
    for url in urls:
        print(f"Scraping: {url}")
        emails = scrape_single_url(url)
        all_emails.extend(emails)
        time.sleep(1)
    
    unique_emails = sorted(set(all_emails))
    
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Email'])
        for email in unique_emails:
            writer.writerow([email])
    
    print(f"✅ Found {len(unique_emails)} emails. Saved to {output_file}")

# --- RUN THE SCRAPER ---
if __name__ == "__main__":
    # Option A: Test with one URL
    url = "https://wikipedia.org"
    print(f"🔍 Scraping: {url}")
    emails = scrape_single_url(url)
    print(f"✅ Found {len(emails)} emails:")
    for email in emails:
        print(f"  - {email}")
    
    # Option B: Scrape multiple URLs (uncomment to use)
    # scrape_multiple_urls('urls.txt', 'emails_output.csv')