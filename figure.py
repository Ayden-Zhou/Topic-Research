import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import math

# 读取 topic.csv
df = pd.read_csv('topic.csv')

# 年份列表
years = [2023, 2024, 2025]

# 设置 ICLR 风格（使用 seaborn-whitegrid 模拟学术风格）
# plt.style.use('seaborn-whitegrid')
# 改为手动设置网格
plt.rcParams['grid.color'] = 'lightgray'
plt.rcParams['axes.facecolor'] = 'white'
plt.rcParams['axes.edgecolor'] = 'black'
plt.rcParams['grid.linestyle'] = '-'
plt.rcParams['grid.alpha'] = 0.5

for index, row in df.iterrows():
    topic = row['Topic']
    # 提取英文部分，如果存在
    if '(' in topic and ')' in topic:
        topic_english = topic.split('(')[1].split(')')[0].strip()
    else:
        topic_english = topic

    if topic.lower() == 'others':
        continue  # 跳过 'others'

    # 获取数据
    cites = [row[f'{y}_Cites'] for y in years]
    counts = [row[f'{y}_Count'] for y in years]

    # 创建图表
    fig, ax1 = plt.subplots(figsize=(12, 6))  # 高:宽=1:2

    # 折线图：Sum of Average Citations per Year
    ax1.plot(years, cites, color='steelblue', linestyle='-', label='Sum of Citations per Year', zorder=3,
             marker='o', markersize=6, markerfacecolor='none', markeredgecolor='steelblue')  # 添加小圆环标记
    ax1.set_ylabel('Sum of Citations', color='black', fontsize=15)  # 调小字体
    ax1.tick_params(axis='y', labelcolor='black')
    ax1.tick_params(axis='x', labelcolor='black')  # X轴刻度黑色
    ax1.tick_params(axis='y', labelcolor='black')  # 确保Y轴刻度黑色，但已设置
    ax1.set_xticks([2023, 2023.5, 2024, 2024.5, 2025])  # 添加中间刻度
    ax1.set_xticklabels(['2023', '', '2024', '', '2025'])  # 不标注中间刻度
    ax1.set_ylim(0, max(cites) * 1.25 if max(cites) > 0 else 1)  # Y轴范围为最大值的1.25倍
    ax1.set_title(topic_english, fontsize=15)  # 使用英文名称

    # 双轴：柱状图
    ax2 = ax1.twinx()
    ax2.bar(years, counts, alpha=0.5, color='lightsteelblue', label='Count', width=0.3, zorder=1)  # 设置zorder低于线
    ax2.set_ylabel('Count', color='black', fontsize=15)  # 调小字体
    ax2.tick_params(axis='y', labelcolor='black')  # 确保Y轴刻度黑色
    max_count = max(counts) * 1.25 if max(counts) > 0 else 1
    ax2.set_ylim(0, math.ceil(max_count))  # 向上取整上限
    ax2.yaxis.set_major_locator(MaxNLocator(integer=True))  # 强制刻度为整数

    # 调整层级以确保ax1在上
    ax1.set_zorder(ax2.get_zorder() + 1)
    ax1.patch.set_visible(False)

    # 添加折线图点上方文本
    offset = max(cites) * 0.02 if max(cites) > 0 else 0.1  # 计算偏移
    for x, y in zip(years, cites):
        ax1.text(x, y + offset, f'{y:.1f}', color='black', fontsize=12, ha='center', va='bottom')

    # 添加柱状图底部文本（y=0.5 on ax2）
    for x, count in zip(years, counts):
        ax2.text(x, 0.5, f'{count:.0f}', color='black', fontsize=12, ha='center', va='bottom')

    # 图例
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper right', fontsize=12)  # 增大字体0.5号，假设至12

    # 浅灰色网格
    ax1.grid(True, color='lightgray')

    # 调整间距
    plt.tight_layout(rect=[0, 0, 1, 1])  # 移除下方空间，因为标题移到上方

    # 保存图表
    safe_topic = topic.replace(' ', '_').replace('(', '').replace(')', '').replace('/', '_')
    plt.savefig(f'{safe_topic}_trend.png')
    plt.close()

print("所有 topic 的图表已生成。")
