import requests 
from bs4 import BeautifulSoup

def fetch_website_content(url:str)-> str:
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()  # Raise an error for bad responses

    soup = BeautifulSoup(response.text, 'html.parser')
    #Remove unwanted tags
    for tag in soup(['script', 'style','noscript']):
        tag.decompose()
    
    text=soup.get_text(separator='\n')
    lines = (line.strip() for line in text.splitlines())
    cleaned = '\n'.join(line for line in lines if line)

    # Prevent sending extremely large pages
    return cleaned[:12000]  # Limit to first 12,000 characters