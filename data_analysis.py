import pandas as pd



def generate_topic_csv(input_file='LLM_corr.csv', output_file='topic.csv'):
    df = pd.read_csv(input_file, encoding='utf-8')
    df['Year'] = df['Year'].astype(int)
    grouped = df.groupby(['Topic', 'Year']).agg(
        Cites=('CitesPerYear', 'sum'),
        Count=('Title', 'count')
    ).reset_index()
    pivot = grouped.pivot(index='Topic', columns='Year', values=['Cites', 'Count'])
    pivot.columns = [f"{col[1]}_{col[0]}" for col in pivot.columns]
    pivot = pivot.reset_index()
    years = sorted(set(grouped['Year']))
    columns_order = ['Topic'] + [f'{year}_Cites' for year in years] + [f'{year}_Count' for year in years]
    pivot = pivot[columns_order]
    pivot.fillna(0, inplace=True)

    for year in years:
        total_cites = grouped[grouped['Year'] == year]['Cites'].sum()
        total_count = grouped[grouped['Year'] == year]['Count'].sum()
        if total_cites > 0:
            pivot[f'{year}_Cites'] = pivot[f'{year}_Cites'] / total_cites
        if total_count > 0:
            pivot[f'{year}_Count'] = pivot[f'{year}_Count'] / total_count

    pivot.to_csv(output_file, index=False, encoding='utf-8')
    print(f"已生成新CSV文件: {output_file}")


if __name__ == "__main__":
    generate_topic_csv()