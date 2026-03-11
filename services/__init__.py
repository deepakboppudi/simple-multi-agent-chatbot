from typing import Dict, Any, List
from services.llm_service import LLMService

class ExtractionAgent:
    def __init__(self, llm: LLMService):
        self.llm = llm

    def get_filters(self, question: str, columns: List[str]) -> Dict[str, Any]:
        prompt = f"""
        You are Agent 1. 
        Identify relevant entities from the user question to filter a DataFrame.
        DataFrame columns: {columns}
        User Question: "{question}"
        Return JSON with keys: "filters" (dict of col:value) and "reasoning" (string).
        """
        return self.llm.ask(prompt, json_mode=True)