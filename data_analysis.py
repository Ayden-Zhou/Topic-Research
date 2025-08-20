import pandas as pd

def normalize_cites(csv_files):
    """
    计算三个表格中的每篇文章的年均引用量 / 表格的总年均引用量，并生成为表格中的一列。
    :param csv_files: 列表，包含三个CSV文件路径，例如 ['LLM_2023.csv', 'LLM_2024.csv', 'LLM_2025.csv']
    """
    global_total_cites = 0
    for file in csv_files:
        df_temp = pd.read_csv(file, sep=',', encoding='utf-8', on_bad_lines='skip')
        global_total_cites += df_temp['CitesPerYear'].sum()

    for file in csv_files:
        df = pd.read_csv(file, sep=',', encoding='utf-8', on_bad_lines='skip')
        
        # 添加新列：每篇文章的Normalized_Cites
        df['Normalized_Cites'] = df['CitesPerYear'] / global_total_cites
        
        # 保存回原文件（覆盖）
        df.to_csv(file, index=False, encoding='utf-8')
        print(f"已处理并覆盖文件: {file}")


def generate_topic_csv(csv_files=['LLM_2023.csv', 'LLM_2024.csv', 'LLM_2025.csv'], output_file='topic.csv'):
    data = {}
    for file in csv_files:
        year = file.split('_')[1].split('.')[0]  # 如 '2023'
        df = pd.read_csv(file, encoding='utf-8')
        cites_grouped = df.groupby('ChatGPT')['CitesPerYear'].sum().reset_index()
        count_grouped = df.groupby('ChatGPT').size().reset_index(name='Count')
        grouped = pd.merge(cites_grouped, count_grouped, on='ChatGPT', how='outer')
        grouped.columns = ['Topic', f'{year}_Cites', f'{year}_Count']
        data[year] = grouped
    
    # 合并所有年份的数据
    from functools import reduce
    if data:
        merged = reduce(lambda left, right: pd.merge(left, right, on='Topic', how='outer'), data.values())
        merged.fillna(0, inplace=True)
        
        # 调整列顺序
        columns_order = ['Topic'] + [f'{year}_Cites' for year in ['2023', '2024', '2025']] + [f'{year}_Count' for year in ['2023', '2024', '2025']]
        merged = merged[columns_order]
        
        merged.to_csv(output_file, index=False, encoding='utf-8')
        print(f"已生成新CSV文件: {output_file}")
    else:
        print("没有提供CSV文件。")


if __name__ == "__main__":
    csv_files = ['LLM_2023.csv', 'LLM_2024.csv', 'LLM_2025.csv']
    normalize_cites(csv_files)
    generate_topic_csv(csv_files)