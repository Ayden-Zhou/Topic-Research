
import pandas as pd
import argparse
import os

def clean_column():
     # Get all CSV files in current directory except topic.csv
        csv_files = [f for f in os.listdir('.') if f.endswith('.csv') and f != 'topic.csv']
        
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
        # Load LLM_corr.csv titles
        if not os.path.exists('LLM_corr.csv'):
            print("LLM_corr.csv not found.")
            exit(1)
        llm_df = pd.read_csv('LLM_corr.csv')
        llm_titles = set(llm_df['Title'].str.lower())
        
        # Get all CSV files except LLM_corr.csv and topic.csv
        csv_files = [f for f in os.listdir('.') if f.endswith('.csv') and f != 'LLM_corr.csv' and f != 'topic.csv']
        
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
        csv_files = [f for f in os.listdir('.') if f.endswith('.csv') and f != 'topic.csv']
        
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

def get_corr_cites():
    try:
        # Get all CSV files except topic.csv and those with _corr
        csv_files = [f for f in os.listdir('.') if f.endswith('.csv') and f != 'topic.csv' and '_corr' not in f]
        
        for file in csv_files:
            df = pd.read_csv(file)
            if 'Year' not in df.columns or 'CitesPerYear' not in df.columns:
                print(f"Skipping {file}: Missing 'Year' or 'CitesPerYear' column.")
                continue
            
            # Adjust CitesPerYear based on Year
            def adjust(x, y):
                if y == 2023:
                    return x * 2 / 2.14
                elif y == 2024:
                    return x * 1 / 1.14
                elif y == 2025:
                    return x / 0.32
                return x  # No change if year not matching
            
            df['CitesPerYear'] = df.apply(lambda row: adjust(row['CitesPerYear'], row['Year']), axis=1)
            
            # Overwrite original
            df.to_csv(file, index=False)
            
            # Rename to _corr.csv
            new_file = file.replace('.csv', '_corr.csv')
            os.rename(file, new_file)
            print(f"Processed and renamed {file} to {new_file}")
    except Exception as e:
        print(f"Error: {e}")

def clean_llm_duplicates():
    try:
        df = pd.read_csv('LLM_corr.csv')
        if 'Title' not in df.columns:
            print("No 'Title' column in LLM_corr.csv.")
            return
        df = df.drop_duplicates(subset=['Title'])
        df.to_csv('LLM_corr.csv', index=False)
        print("Removed duplicates from LLM_corr.csv based on Title.")
    except Exception as e:
        print(f"Error: {e}")


# Example usage
# clean_csv()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Clean CSV files")
    parser.add_argument('--clean_column', action='store_true', help="Clean and order columns in all CSV files in the directory")
    parser.add_argument('--clean_dup', action='store_true', help="Remove duplicate rows based on LLM.csv titles")
    parser.add_argument('--clean_low_cites', action='store_true', help="Remove rows with CitesPerYear < 20 in CSV files except Topic.csv")
    parser.add_argument('--get_corr_cites', action='store_true', help="Adjust CitesPerYear and save as _corr.csv")
    parser.add_argument('--clean', action='store_true', help="Remove duplicate rows in LLM_corr.csv based on Title")
    
    args = parser.parse_args()
    
    if args.clean_column:
        clean_column()
    elif args.clean_dup:
        clean_dup()
    elif args.clean_low_cites:
        clean_low_cites()
    elif args.get_corr_cites:
        get_corr_cites()
    elif args.clean:
        clean_llm_duplicates()
    else:
        print("No argument provided")

