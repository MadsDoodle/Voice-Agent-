"""
Chat LLM
Handles general conversation using an LLM
"""

import os
import asyncio
from typing import List, Dict

# You can use different LLM providers:
# Option 1: OpenAI (requires: pip install openai)
# Option 2: Anthropic Claude (requires: pip install anthropic)
# Option 3: Ollama for local models (requires: pip install ollama)
# Option 4: Any other API

# Uncomment your chosen provider:
# import openai
# import anthropic
# import ollama


class ChatLLM:
    def __init__(self, provider="simple"):
        """
        Initialize chat LLM
        
        Args:
            provider: "openai", "anthropic", "ollama", or "simple"
        """
        self.provider = provider
        self.system_prompt = """You are a helpful voice assistant. Keep your responses:
- Brief (1-3 sentences max for most queries)
- Conversational and natural
- Friendly but not overly chatty
- Clear and direct

You can help with general questions, but remember:
- For web searches, suggest the user ask you to search
- For opening websites, suggest commands like "open Google"
- Keep technical explanations simple
"""
        
        if provider == "openai":
            self._init_openai()
        elif provider == "anthropic":
            self._init_anthropic()
        elif provider == "ollama":
            self._init_ollama()
        else:
            # Simple fallback responses
            self.provider = "simple"
    
    def _init_openai(self):
        """Initialize OpenAI"""
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            # openai.api_key = api_key
            print("OpenAI configured")
        else:
            print("OPENAI_API_KEY not found, using simple responses")
            self.provider = "simple"
    
    def _init_anthropic(self):
        """Initialize Anthropic Claude"""
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if api_key:
            # self.client = anthropic.Anthropic(api_key=api_key)
            print("Anthropic configured")
        else:
            print("ANTHROPIC_API_KEY not found, using simple responses")
            self.provider = "simple"
    
    def _init_ollama(self):
        """Initialize Ollama (local)"""
        try:
            # Test if Ollama is running
            # ollama.list()
            print("Ollama configured")
        except:
            print("Ollama not available, using simple responses")
            self.provider = "simple"
    
    async def get_response(self, user_message: str, state) -> str:
        """
        Get chat response
        
        Args:
            user_message: User's message
            state: ConversationState instance
        
        Returns:
            Assistant's response
        """
        if self.provider == "openai":
            return await self._get_openai_response(user_message, state)
        elif self.provider == "anthropic":
            return await self._get_anthropic_response(user_message, state)
        elif self.provider == "ollama":
            return await self._get_ollama_response(user_message, state)
        else:
            return self._get_simple_response(user_message)
    
    async def _get_openai_response(self, user_message: str, state) -> str:
        """Get response from OpenAI"""
        try:
            messages = [{"role": "system", "content": self.system_prompt}]
            messages.extend(state.get_context_for_llm(n=5))
            messages.append({"role": "user", "content": user_message})
            
            # Uncomment when ready:
            # response = await openai.ChatCompletion.acreate(
            #     model="gpt-3.5-turbo",
            #     messages=messages,
            #     max_tokens=150,
            #     temperature=0.7
            # )
            # return response.choices[0].message.content.strip()
            
            return "OpenAI integration needs to be configured."
            
        except Exception as e:
            print(f"OpenAI error: {e}")
            return self._get_simple_response(user_message)
    
    async def _get_anthropic_response(self, user_message: str, state) -> str:
        """Get response from Anthropic Claude"""
        try:
            messages = state.get_context_for_llm(n=5)
            messages.append({"role": "user", "content": user_message})
            
            # Uncomment when ready:
            # message = self.client.messages.create(
            #     model="claude-3-haiku-20240307",
            #     max_tokens=150,
            #     system=self.system_prompt,
            #     messages=messages
            # )
            # return message.content[0].text.strip()
            
            return "Anthropic integration needs to be configured."
            
        except Exception as e:
            print(f"Anthropic error: {e}")
            return self._get_simple_response(user_message)
    
    async def _get_ollama_response(self, user_message: str, state) -> str:
        """Get response from Ollama (local)"""
        try:
            messages = [{"role": "system", "content": self.system_prompt}]
            messages.extend(state.get_context_for_llm(n=5))
            messages.append({"role": "user", "content": user_message})
            
            # Uncomment when ready:
            # response = ollama.chat(
            #     model='llama2',  # or 'mistral', 'phi', etc.
            #     messages=messages
            # )
            # return response['message']['content'].strip()
            
            return "Ollama integration needs to be configured."
            
        except Exception as e:
            print(f"Ollama error: {e}")
            return self._get_simple_response(user_message)
    
    def _get_simple_response(self, user_message: str) -> str:
        """
        Simple rule-based responses (fallback)
        """
        message_lower = user_message.lower()
        
        # Greetings
        if any(word in message_lower for word in ["hello", "hi", "hey"]):
            return "Hello! How can I help you?"
        
        # How are you
        if "how are you" in message_lower:
            return "I'm doing well, thank you! How can I assist you?"
        
        # Thanks
        if any(word in message_lower for word in ["thank", "thanks"]):
            return "You're welcome!"
        
        # Name
        if "your name" in message_lower or "who are you" in message_lower:
            return "I'm your voice assistant. I can open websites, search the web, and chat with you!"
        
        # Weather (suggest search)
        if "weather" in message_lower:
            return "I can't check the weather directly, but I can search for it. Just say 'search for weather'."
        
        # Default
        return "I'm not sure about that. You can ask me to open websites, search the web, or check the time. Say 'help' for more options."