"""
Browser Skill
Opens websites and search results
"""

import webbrowser
from urllib.parse import quote_plus


class BrowserSkill:
    def __init__(self):
        # Common site mappings
        self.sites = {
            "google": "https://www.google.com",
            "youtube": "https://www.youtube.com",
            "gmail": "https://mail.google.com",
            "facebook": "https://www.facebook.com",
            "twitter": "https://www.twitter.com",
            "reddit": "https://www.reddit.com",
            "github": "https://www.github.com",
            "wikipedia": "https://www.wikipedia.org",
            "amazon": "https://www.amazon.com",
            "netflix": "https://www.netflix.com",
        }
    
    async def open_site(self, site_name):
        """
        Open a website by name
        
        Args:
            site_name: Name of site (e.g., "google", "youtube")
        
        Returns:
            Response text
        """
        site_name = site_name.lower()
        
        if site_name in self.sites:
            url = self.sites[site_name]
            webbrowser.open(url)
            return f"Opening {site_name.title()}."
        else:
            # Try to open as URL
            if "." in site_name:
                url = site_name if site_name.startswith("http") else f"https://{site_name}"
                webbrowser.open(url)
                return f"Opening {site_name}."
            else:
                return f"I don't know how to open {site_name}. Try being more specific."
    
    async def open_url(self, url):
        """
        Open a specific URL
        
        Args:
            url: Full URL to open
        
        Returns:
            Response text
        """
        if not url.startswith("http"):
            url = f"https://{url}"
        
        webbrowser.open(url)
        return f"Opening that link."
    
    async def open_search_results(self, query, search_engine="google"):
        """
        Open search results in browser
        
        Args:
            query: Search query
            search_engine: Which search engine to use
        
        Returns:
            Response text
        """
        encoded_query = quote_plus(query)
        
        search_urls = {
            "google": f"https://www.google.com/search?q={encoded_query}",
            "bing": f"https://www.bing.com/search?q={encoded_query}",
            "duckduckgo": f"https://duckduckgo.com/?q={encoded_query}",
        }
        
        url = search_urls.get(search_engine, search_urls["google"])
        webbrowser.open(url)
        
        return f"Opened search results for '{query}'."