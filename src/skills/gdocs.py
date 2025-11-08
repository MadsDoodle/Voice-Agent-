"""
Google Docs Skill (Optional)
Dictation to Google Docs - requires setup

To use this:
1. Install google-api-python-client: pip install google-api-python-client google-auth
2. Set up OAuth credentials in Google Cloud Console
3. Enable Google Docs API
4. Download credentials.json
"""

import os
from typing import Optional

# Uncomment when ready to set up:
# from google.oauth2.credentials import Credentials
# from google_auth_oauthlib.flow import InstalledAppFlow
# from google.auth.transport.requests import Request
# from googleapiclient.discovery import build
# import pickle


class GoogleDocsSkill:
    def __init__(self):
        self.service = None
        self.enabled = False
        self.current_doc_id = None
        
        # Uncomment when ready:
        # self._init_docs_api()
    
    def _init_docs_api(self):
        """Initialize Google Docs API"""
        SCOPES = ['https://www.googleapis.com/auth/documents']
        
        try:
            creds = None
            # Token file stores user's access and refresh tokens
            if os.path.exists('token.pickle'):
                with open('token.pickle', 'rb') as token:
                    creds = pickle.load(token)
            
            # If no valid credentials, let user log in
            if not creds or not creds.valid:
                if creds and creds.expired and creds.refresh_token:
                    creds.refresh(Request())
                else:
                    flow = InstalledAppFlow.from_client_secrets_file(
                        'credentials.json', SCOPES)
                    creds = flow.run_local_server(port=0)
                
                # Save credentials for next run
                with open('token.pickle', 'wb') as token:
                    pickle.dump(creds, token)
            
            # Build the service
            # self.service = build('docs', 'v1', credentials=creds)
            # self.enabled = True
            # print("Google Docs integration enabled")
            
        except Exception as e:
            print(f"Google Docs init error: {e}")
            self.enabled = False
    
    async def create_document(self, title: str = "Voice Dictation"):
        """
        Create a new Google Doc
        
        Args:
            title: Document title
        
        Returns:
            Response text
        """
        if not self.enabled:
            return "Google Docs is not configured."
        
        try:
            doc = self.service.documents().create(body={'title': title}).execute()
            self.current_doc_id = doc.get('documentId')
            doc_url = f"https://docs.google.com/document/d/{self.current_doc_id}/edit"
            
            # Open in browser
            import webbrowser
            webbrowser.open(doc_url)
            
            return f"Created document '{title}' and opened it in your browser."
            
        except Exception as e:
            print(f"Doc creation error: {e}")
            return "I couldn't create a document."
    
    async def insert_text(self, text: str, doc_id: Optional[str] = None):
        """
        Insert text into a document
        
        Args:
            text: Text to insert
            doc_id: Document ID (uses current doc if not provided)
        
        Returns:
            Response text
        """
        if not self.enabled:
            return "Google Docs is not configured."
        
        doc_id = doc_id or self.current_doc_id
        
        if not doc_id:
            return "No document is open. Create or open a document first."
        
        try:
            requests = [{
                'insertText': {
                    'location': {'index': 1},
                    'text': text + '\n'
                }
            }]
            
            self.service.documents().batchUpdate(
                documentId=doc_id,
                body={'requests': requests}
            ).execute()
            
            return "Text added to document."
            
        except Exception as e:
            print(f"Text insert error: {e}")
            return "I couldn't add text to the document."
    
    async def start_dictation(self):
        """
        Start dictation mode
        
        Returns:
            Response text
        """
        if not self.enabled:
            return "Google Docs is not configured."
        
        if not self.current_doc_id:
            await self.create_document("Voice Dictation")
        
        return "Dictation mode started. Everything you say will be added to the document."
    
    async def stop_dictation(self):
        """Stop dictation mode"""
        return "Dictation mode stopped."