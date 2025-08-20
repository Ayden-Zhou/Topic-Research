
import pandas as pd
import argparse
import os

def clean_column():
     # Get all CSV files in current directory
        csv_files = [f for f in os.listdir('.') if f.endswith('.csv')]
        
        for file in csv_files:
            try:
                df = pd.read_csv(file)
                # Define desired columns in order
                desired_columns = ['CitesPerYear', 'Year', 'Title', 'Abstract', 'Topic']
                # Get existing desired columns
                available_columns = [col for col in desired_columns if col in df.columns]
                
                # Check if current columns match exactly
                current_columns = df.columns.tolist()
                if set(current_columns) == set(available_columns) and current_columns == available_columns:
                    print(f"Skipping {file}: already matches desired columns.")
                    continue
                
                # Select and order
                df = df[available_columns]
                
                # Overwrite
                df.to_csv(file, index=False)
                print(f"Processed {file} with columns: {available_columns}")
            except Exception as e:
                print(f"Error processing {file}: {e}")

def clean_dup():
    try:
        # Load LLM.csv titles
        if not os.path.exists('LLM.csv'):
            print("LLM.csv not found.")
            exit(1)
        llm_df = pd.read_csv('LLM.csv')
        llm_titles = set(llm_df['Title'].str.lower())
        
        # Get all CSV files except LLM.csv
        csv_files = [f for f in os.listdir('.') if f.endswith('.csv') and f != 'LLM.csv']
        
        for file in csv_files:
            df = pd.read_csv(file)
            if 'Title' not in df.columns:
                print(f"Skipping {file}: No 'Title' column.")
                continue
                
            # Filter rows
            df = df[~df['Title'].str.lower().isin(llm_titles)]
            
            # Overwrite
            df.to_csv(file, index=False)
            print(f"Processed {file} for duplicates.")
    except Exception as e:
            print(f"Error: {e}")

def clean_low_cites():
    try:
        # Get all CSV files except Topic.csv
        csv_files = [f for f in os.listdir('.') if f.endswith('.csv') and f != 'Topic.csv']
        
        for file in csv_files:
            df = pd.read_csv(file)
            if 'CitesPerYear' not in df.columns:
                print(f"Skipping {file}: No 'CitesPerYear' column.")
                continue
            
            # Filter rows where CitesPerYear >= 20
            df = df[df['CitesPerYear'] >= 20]
            
            # Overwrite
            df.to_csv(file, index=False)
            print(f"Processed {file} for low cites removal.")
    except Exception as e:
        print(f"Error: {e}")


# Example usage
# clean_csv()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Clean CSV files")
    parser.add_argument('--clean_column', action='store_true', help="Clean and order columns in all CSV files in the directory")
    parser.add_argument('--clean_dup', action='store_true', help="Remove duplicate rows based on LLM.csv titles")
    parser.add_argument('--clean_low_cites', action='store_true', help="Remove rows with CitesPerYear < 20 in CSV files except Topic.csv")
    
    args = parser.parse_args()
    
    if args.clean_column:
        clean_column()
    elif args.clean_dup:
        clean_dup()
    elif args.clean_low_cites:
        clean_low_cites()
    else:
        print("No argument provided")

