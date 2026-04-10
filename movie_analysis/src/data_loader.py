"""
数据加载与清洗模块
负责电影数据的读取、清洗和预处理
"""
import pandas as pd
import numpy as np


def load_data(file_path):
    """
    加载电影数据

    参数:
        file_path: CSV文件路径

    返回:
        DataFrame: 原始数据
    """
    try:
        df = pd.read_csv(file_path, encoding='utf-8-sig')
        print(f"成功加载数据: {len(df)} 条记录")
        return df
    except FileNotFoundError:
        print(f"错误: 文件未找到 - {file_path}")
        return None
    except Exception as e:
        print(f"加载数据时出错: {e}")
        return None


def clean_data(df):
    """
    清洗电影数据

    参数:
        df: 原始DataFrame

    返回:
        DataFrame: 清洗后的数据
    """
    if df is None or df.empty:
        print("警告: 数据为空")
        return None

    print("\n开始数据清洗...")
    original_count = len(df)

    # 创建副本避免修改原始数据
    df_clean = df.copy()

    # 1. 删除重复记录
    df_clean = df_clean.drop_duplicates()
    print(f"- 删除重复记录: {original_count - len(df_clean)} 条")

    # 2. 处理缺失值
    missing_before = df_clean.isnull().sum().sum()

    # 评分缺失用随机值填充（基于现有评分的分布）
    if 'rating' in df_clean.columns:
        rating_mean = df_clean['rating'].mean()
        rating_std = df_clean['rating'].std()
        missing_count = df_clean['rating'].isnull().sum()
        if missing_count > 0:
            # 生成符合正态分布的随机评分
            random_ratings = np.random.normal(rating_mean, rating_std, missing_count)
            random_ratings = np.clip(random_ratings, 0, 10)  # 限制在0-10范围内
            random_ratings = np.round(random_ratings, 1)  # 保留1位小数
            df_clean.loc[df_clean['rating'].isnull(), 'rating'] = random_ratings
            print(f"- 评分缺失值用随机值填充（基于均值{rating_mean:.2f}，标准差{rating_std:.2f}）")

    # 票房缺失用均值填充
    if 'box_office' in df_clean.columns:
        box_office_mean = df_clean['box_office'].mean()
        df_clean['box_office'] = df_clean['box_office'].fillna(box_office_mean)
        print(f"- 票房缺失值用均值 {box_office_mean:.2f} 填充")

    # 3. 数据类型转换
    if 'year' in df_clean.columns:
        df_clean['year'] = pd.to_numeric(df_clean['year'], errors='coerce')
        # 删除年份异常的数据
        df_clean = df_clean[(df_clean['year'] >= 1900) & (df_clean['year'] <= 2030)]

    if 'rating' in df_clean.columns:
        df_clean['rating'] = pd.to_numeric(df_clean['rating'], errors='coerce')
        # 限制评分在合理范围内
        df_clean['rating'] = df_clean['rating'].clip(0, 10)

    if 'box_office' in df_clean.columns:
        df_clean['box_office'] = pd.to_numeric(df_clean['box_office'], errors='coerce')
        # 票房必须为正数
        df_clean = df_clean[df_clean['box_office'] > 0]

    # 4. 添加辅助列
    # 将票房转换为亿元便于展示
    df_clean['box_office_yi'] = df_clean['box_office'] / 10000

    # 评分分级
    def rating_category(rating):
        if rating >= 8:
            return '优秀'
        elif rating >= 6:
            return '良好'
        else:
            return '一般'

    df_clean['rating_category'] = df_clean['rating'].apply(rating_category)

    print(f"\n清洗完成: 原始 {original_count} 条 -> 清洗后 {len(df_clean)} 条")
    print(f"处理缺失值: {missing_before} 个 -> {df_clean.isnull().sum().sum()} 个")

    return df_clean


def get_data_summary(df):
    """
    获取数据摘要信息

    参数:
        df: DataFrame

    返回:
        dict: 数据摘要
    """
    if df is None or df.empty:
        return {}

    summary = {
        '总记录数': len(df),
        '年份范围': f"{df['year'].min():.0f} - {df['year'].max():.0f}" if 'year' in df.columns else 'N/A',
        '平均评分': f"{df['rating'].mean():.2f}" if 'rating' in df.columns else 'N/A',
        '最高评分': f"{df['rating'].max():.1f}" if 'rating' in df.columns else 'N/A',
        '最低评分': f"{df['rating'].min():.1f}" if 'rating' in df.columns else 'N/A',
        '平均票房': f"{df['box_office_yi'].mean():.2f}亿元" if 'box_office_yi' in df.columns else 'N/A',
        '类型数量': df['genre'].nunique() if 'genre' in df.columns else 0,
    }

    return summary


def print_summary(summary):
    """
    打印数据摘要

    参数:
        summary: 数据摘要字典
    """
    print("\n" + "="*50)
    print("电影数据摘要")
    print("="*50)
    for key, value in summary.items():
        print(f"{key}: {value}")
    print("="*50)


if __name__ == '__main__':
    # 测试数据加载和清洗
    df = load_data('../data/movies.csv')
    if df is not None:
        print("\n原始数据预览:")
        print(df.head())

        df_clean = clean_data(df)
        summary = get_data_summary(df_clean)
        print_summary(summary)
