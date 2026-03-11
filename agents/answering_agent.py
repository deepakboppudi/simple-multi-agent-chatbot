import pandas as pd
from services.llm_service import LLMService

class AnsweringAgent:
    def __init__(self, llm: LLMService):
        self.llm = llm

    def generate_answer(self, question: str, data: pd.DataFrame) -> str:
        if data.empty:
            return "I'm sorry, I couldn't find any data matching those criteria."
        
        prompt = f"""
        You are Agent 2. 
        Answer the question based ONLY on this filtered data:
        {data.to_string(index=False)}
        Question: {question}
        """
        return self.llm.ask(prompt)