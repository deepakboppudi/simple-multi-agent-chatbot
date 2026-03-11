import pandas as pd
import pytest

from main import apply_filters, multi_agent_chatbot, df


# simple DataFrame for testing
@pytest.fixture
def sample_df():
    data = {"name": ["Alice", "Bob", "Charlie", "Sam"],
            "city": ["New York", "Paris", "New York", "London"],
            "age": [25, 30, 35, 25],
            "hobby": ["reading", "music", "sports", "reading"]}
    return pd.DataFrame(data)


def test_apply_filters_single_value(sample_df):
    filters = {"city": "New York"}
    result = apply_filters(sample_df, filters)
    assert all(result["city"] == "New York")
    assert len(result) == 2


def test_apply_filters_multiple_values(sample_df):
    filters = {"age": [25, 35]}
    result = apply_filters(sample_df, filters)
    assert set(result["age"]) == {25, 35}
    assert len(result) == 3


def test_apply_filters_combined(sample_df):
    filters = {"city": "New York", "age": 25}
    result = apply_filters(sample_df, filters)
    assert len(result) == 1
    assert result.iloc[0]["name"] == "Alice"


class DummyResponse:
    def __init__(self, text):
        self.text = text


def test_multi_agent_chatbot(monkeypatch):
    # patch agent1 to return a known filter
    def fake_agent1(question, df_columns):
        return {"filters": {"city": "Paris"}, "reasoning": "test"}

    def fake_agent2(question, filtered_df):
        return "fake answer"

    monkeypatch.setattr("main.agent1_extract_entities_and_filter", fake_agent1)
    monkeypatch.setattr("main.agent2_answer", fake_agent2)

    answer = multi_agent_chatbot("Where are people located?")
    assert answer == "fake answer"
