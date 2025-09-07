#!/usr/bin/env python3
"""
get_abstract.py - 从reasoning.csv中提取arxiv链接并获取文章摘要

此脚本读取reasoning.csv文件，从Source列中提取arxiv链接，
使用arxiv API获取文章摘要，并将摘要添加到新列中。
"""

import csv
import re
import time
import logging
from typing import List, Tuple, Optional
import requests
from bs4 import BeautifulSoup

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class ArxivAbstractFetcher:
    """用于获取arxiv论文摘要的类"""

    def __init__(self, delay: float = 1.0):
        """
        初始化获取器

        Args:
            delay: 请求之间的延迟时间（秒），避免被限制
        """
        self.delay = delay
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def extract_arxiv_id(self, url: str) -> Optional[str]:
        """
        从URL中提取arxiv ID

        Args:
            url: arxiv链接

        Returns:
            arxiv ID 或 None（如果不是有效的arxiv链接）
        """
        # 匹配arxiv.org/abs/格式的链接
        pattern = r'arxiv\.org/abs/(\d+\.\d+|\d+)'
        match = re.search(pattern, url)
        if match:
            return match.group(1)
        return None

    def get_abstract_from_arxiv(self, arxiv_id: str) -> Optional[str]:
        """
        从arxiv获取摘要

        Args:
            arxiv_id: arxiv论文ID

        Returns:
            论文摘要 或 None（如果获取失败）
        """
        try:
            # 构建arxiv API URL
            api_url = f"https://export.arxiv.org/abs/{arxiv_id}"

            # 发送请求
            response = self.session.get(api_url, timeout=10)
            response.raise_for_status()

            # 解析HTML
            soup = BeautifulSoup(response.content, 'html.parser')

            # 查找摘要
            abstract_block = soup.find('blockquote', class_='abstract')
            if abstract_block:
                # 移除"Abstract:"前缀
                abstract_text = abstract_block.get_text()
                abstract_text = re.sub(r'^Abstract:\s*', '', abstract_text, flags=re.IGNORECASE)
                return abstract_text.strip()

            # 备用方法：查找包含abstract的meta标签
            meta_abstract = soup.find('meta', attrs={'name': 'citation_abstract'})
            if meta_abstract and meta_abstract.get('content'):
                return meta_abstract['content'].strip()

            logger.warning(f"Could not find abstract for {arxiv_id}")
            return None

        except requests.RequestException as e:
            logger.error(f"Failed to fetch abstract for {arxiv_id}: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error fetching abstract for {arxiv_id}: {e}")
            return None

    def process_csv(self, input_file: str, output_file: Optional[str] = None, max_rows: Optional[int] = None) -> None:
        """
        处理CSV文件，添加摘要列

        Args:
            input_file: 输入CSV文件路径
            output_file: 输出CSV文件路径，如果为None则覆盖原文件
            max_rows: 最大处理行数，用于测试
        """
        if output_file is None:
            output_file = input_file

        rows = []
        processed_count = 0
        arxiv_count = 0

        try:
            # 读取CSV文件
            with open(input_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                fieldnames = reader.fieldnames + ['Abstract'] if 'Abstract' not in reader.fieldnames else reader.fieldnames

                for row in reader:
                    rows.append(row)
                    processed_count += 1

            logger.info(f"Read {processed_count} rows from {input_file}")

            # 处理每一行
            rows_to_process = rows[:max_rows] if max_rows else rows
            for i, row in enumerate(rows_to_process):
                source_url = row.get('Source', '')
                arxiv_id = self.extract_arxiv_id(source_url)

                if arxiv_id:
                    arxiv_count += 1
                    logger.info(f"Processing arxiv ID: {arxiv_id} ({i+1}/{len(rows_to_process)})")

                    # 获取摘要
                    abstract = self.get_abstract_from_arxiv(arxiv_id)
                    row['Abstract'] = abstract if abstract else ''

                    # 添加延迟避免被限制
                    if i < len(rows_to_process) - 1:  # 不是最后一行
                        time.sleep(self.delay)
                else:
                    row['Abstract'] = ''  # 非arxiv链接设置为空
                    logger.debug(f"Skipping non-arxiv URL: {source_url}")

            # 写入更新后的CSV文件
            with open(output_file, 'w', encoding='utf-8', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(rows_to_process)

            logger.info(f"Processed {processed_count} rows, found {arxiv_count} arxiv links")
            logger.info(f"Results saved to {output_file}")

        except FileNotFoundError:
            logger.error(f"File not found: {input_file}")
        except Exception as e:
            logger.error(f"Error processing CSV: {e}")

def main():
    """主函数"""
    input_file = "/Users/zhouyunfan/Desktop/MyProjects/Topic_Research/reasoning/reasoning.csv"
    output_file = "/Users/zhouyunfan/Desktop/MyProjects/Topic_Research/reasoning/reasoning_with_abstracts.csv"

    # 设置为False以处理所有行，True为测试模式只处理前5行
    test_mode = False
    max_rows = 5 if test_mode else None
    if test_mode:
        output_file = "/Users/zhouyunfan/Desktop/MyProjects/Topic_Research/reasoning/reasoning_test.csv"
        logger.info("Running in test mode - processing only first 5 rows")
    else:
        logger.info("Running in full mode - processing all rows")

    fetcher = ArxivAbstractFetcher(delay=1.5)  # 1.5秒延迟
    fetcher.process_csv(input_file, output_file, max_rows)

if __name__ == "__main__":
    main()
