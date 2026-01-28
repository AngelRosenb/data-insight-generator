# agents/data_cleaner.py
import pandas as pd

class DataCleanerAgent:
    """Agent: Cleans the dataset"""

    def clean(self, df: pd.DataFrame) -> pd.DataFrame:
        # Loop through all columns
        for col in df.columns:
            if df[col].dtype in ['int64', 'float64']:
                # Fill numeric missing values with median
                df[col] = df[col].fillna(df[col].median())
            else:
                # Fill non-numeric missing values with mode or 'Unknown'
                if df[col].mode().empty:
                    df[col] = df[col].fillna("Unknown")
                else:
                    df[col] = df[col].fillna(df[col].mode()[0])
        
        # Optional: remove duplicate rows
        df = df.drop_duplicates().reset_index(drop=True)
        return df
