"""
Web Search Skill
Searches the web and provides spoken summaries
"""

import asyncio
import aiohttp
from skills.browser import BrowserSkill


class SearchSkill:
    def __init__(self):
        self.browser = BrowserSkill()
        # You can add a search API key here (e.g., SerpAPI, Brave Search API)
        self.use_api = False  # Set to True if you configure an API
        
    async def search_web(self, query):
        """
        Search the web and provide a summary
        
        Args:
            query: Search query
        
        Returns:
            Spoken response with summary
        """
        # Open search results in browser
        await self.browser.open_search_results(query)
        
        if self.use_api:
            # If you have a search API configured
            results = await self._search_with_api(query)
            summary = self._create_summary(results, query)
        else:
            # Simple response without API
            summary = f"I've opened search results for '{query}' in your browser."
        
        return summary
    
    async def _search_with_api(self, query):
        """
        Search using an API (requires API key)
        
        This is a placeholder - you'll need to:
        1. Sign up for a search API (SerpAPI, Brave, etc.)
        2. Add your API key to config
        3. Implement the actual API call
        
        Args:
            query: Search query
        
        Returns:
            List of search results
        """
        # Placeholder implementation
        # Replace with actual API call
        return []
    
    def _create_summary(self, results, query):
        """
        Create a brief spoken summary from search results
        
        Args:
            results: List of search result dicts
            query: Original search query
        
        Returns:
            Summary text
        """
        if not results:
            return f"I searched for '{query}' but didn't find much. Check the browser for results."
        
        # Take top result
        top_result = results[0]
        title = top_result.get("title", "")
        snippet = top_result.get("snippet", "")
        
        # Create brief summary (2-3 sentences max)
        summary = f"I found some results for '{query}'. "
        
        if title:
            summary += f"The top result is about {title}. "
        
        if snippet:
            # Limit snippet to first sentence or 100 chars
            snippet_short = snippet.split('.')[0][:100]
            summary += f"{snippet_short}. "
        
        summary += "I've opened the full results in your browser."
        
        return summary
    
    async def quick_search(self, query):
        """
        Quick search without opening browser
        Used for internal info gathering
        
        Args:
            query: Search query
        
        Returns:
            Search results or None
        """
        if self.use_api:
            return await self._search_with_api(query)
        return None