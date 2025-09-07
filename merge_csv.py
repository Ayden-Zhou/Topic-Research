
import argparse
import pandas as pd
import os

def main():
    parser = argparse.ArgumentParser(description='Merge a CSV file into LLM_corr.csv and delete the original.')
    parser.add_argument('input_file', type=str, help='The CSV file to merge')
    args = parser.parse_args()

    # Load LLM_corr.csv
    try:
        llm_df = pd.read_csv('LLM_corr.csv')
    except FileNotFoundError:
        llm_df = pd.DataFrame()

    # Load input CSV
    input_df = pd.read_csv(args.input_file)

    # Merge (concat)
    merged_df = pd.concat([llm_df, input_df], ignore_index=True)

    # Save back
    merged_df.to_csv('LLM_corr.csv', index=False)

    # Delete input file
    os.remove(args.input_file)

    print(f"已将 {args.input_file} 合并到 LLM_corr.csv 并删除原文件。")

if __name__ == '__main__':
    main()
