import os
import pandas as pd
from dotenv import load_dotenv
from services.llm_service import LLMService
from utils.data_processor import DataProcessor
from agents.extraction_agent import ExtractionAgent
from agents.answering_agent import AnsweringAgent

load_dotenv()

class MultiAgentChatbot:
    def __init__(self, df: pd.DataFrame):
        self.df = df
        # Dependency Injection
        self.llm = LLMService(api_key=os.getenv("GOOGLE_API_KEY"))
        self.extractor = ExtractionAgent(self.llm)
        self.answerer = AnsweringAgent(self.llm)
        self.processor = DataProcessor()

    def ask(self, question: str):
        # Step 1: Extract intent
        extraction = self.extractor.get_filters(question, list(self.df.columns))
        print(f"\n[AI Reasoning]: {extraction.get('reasoning')}")

        # Step 2: Process data (deterministic logic)
        filtered_df = self.processor.apply_filters(self.df, extraction.get("filters", {}))
        
        # Step 3: Generate human response
        return self.answerer.generate_answer(question, filtered_df)

if __name__ == "__main__":
    # Sample Data
    data = {
        "name": ["Alice", "Bob", "Charlie", "Sam"],
        "city": ["New York", "Paris", "New York", "London"],
        "age": [25, 30, 35, 25],
        "hobby": ["reading", "music", "sports", "reading"]
    }
    df = pd.DataFrame(data)

    bot = MultiAgentChatbot(df)
    query = "Who is 25 years old and what cities are they in?"
    try:
        answer = bot.ask(query)
        print(f"### Final Answer ###\n{answer}")
    except Exception as exc:
        print("Error during LLM call:\n", exc)
        raise