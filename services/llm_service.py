import json
from typing import Any
import google.genai as genai
import os

class LLMService:
    def __init__(self, api_key: str):
        # ensure we actually got an API key
        if not api_key:
            raise ValueError("Missing API key for LLMService; set GOOGLE_API_KEY in your environment")

        self.client = genai.Client(api_key=api_key)
        # let users specify a model via environment variable, or default to a generally-available one
        self.model_id = os.getenv("GENAI_MODEL", "gemini-2.5-flash")

    def ask(self, prompt: str, json_mode: bool = False) -> Any:
        # prepare optional configuration for JSON responses
        config = {"response_mime_type": "application/json"} if json_mode else {}

        try:
            response = self.client.models.generate_content(
                model=self.model_id,
                contents=prompt,
                config=config
            )
        except genai.errors.ClientError as ce:
            # inspect HTTP status for more meaningful guidance
            if ce.status_code == 404:
                raise RuntimeError(
                    f"Model '{self.model_id}' not found or unsupported. "
                    "Check GENAI_MODEL or call ListModels to see available models."
                ) from ce
            elif ce.status_code == 429:
                # quota or rate limit
                raise RuntimeError(
                    "Quota exceeded when calling the LLM. "
                    "Verify your API plan/usage or retry after some time. "
                    f"Original message: {ce}"
                ) from ce
            else:
                raise RuntimeError(
                    f"LLM request failed (status {ce.status_code}). Original error: {ce}"
                ) from ce
        
        if json_mode:
            # Gemini returns a string that we parse into a dict
            return json.loads(response.text)
        return response.text