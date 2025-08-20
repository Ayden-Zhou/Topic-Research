
import pandas as pd

def merge_csvs():
    files = [
        ('LLM_2023.csv', 2023),
        ('LLM_2024.csv', 2024),
        ('LLM_2025.csv', 2025)
    ]
    
    dfs = []
    for file, year in files:
        df = pd.read_csv(file)
        if 'ChatGPT' in df.columns:
            df = df.rename(columns={'ChatGPT': 'Topic'})
        df['Year'] = year
        # Select and order columns
        columns = ['CitesPerYear', 'Year', 'Title', 'Abstract', 'Topic']
        df = df[[col for col in columns if col in df.columns]]
        dfs.append(df)
    
    merged_df = pd.concat(dfs, ignore_index=True)
    merged_df.to_csv('LLM.csv', index=False)
    print("Merged CSV created successfully.")

# Run the function
merge_csvs()
