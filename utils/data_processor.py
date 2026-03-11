import pandas as pd
from typing import Dict, Any

class DataProcessor:
    @staticmethod
    def apply_filters(df: pd.DataFrame, filters: Dict[str, Any]) -> pd.DataFrame:
        working_df = df.copy()
        for col, val in filters.items():
            if col in working_df.columns:
                if isinstance(val, list):
                    working_df = working_df[working_df[col].isin(val)]
                else:
                    working_df = working_df[working_df[col] == val]
        return working_df