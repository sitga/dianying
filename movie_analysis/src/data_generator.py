"""
电影数据生成模块
生成模拟电影数据用于分析演示
"""
import pandas as pd
import numpy as np
import random
from datetime import datetime


def generate_movie_data(n_movies=500, random_seed=42):
    """
    生成模拟电影数据

    参数:
        n_movies: 电影数量，默认500部
        random_seed: 随机种子，保证可重复性

    返回:
        DataFrame: 包含电影数据的DataFrame
    """
    np.random.seed(random_seed)
    random.seed(random_seed)

    # 电影类型列表
    genres = ['动作', '喜剧', '剧情', '科幻', '恐怖', '爱情', '动画', '惊悚', '冒险', '纪录片']

    # 常见电影标题前缀
    title_prefixes = ['星际', '黑暗', '光明', '永恒', '失落', '最后的', '第一', '无限',
                      '秘密', '传奇', '英雄', '命运', '时光', '梦境', '真实', '虚幻',
                      '黄金', '银色', '红色', '蓝色']
    title_suffixes = ['之战', '传说', '故事', '旅程', '冒险', '回忆', '未来', '过去',
                      '世界', '帝国', '王国', '城市', '星球', '海洋', '天空', '大地']

    # 生成电影数据
    data = {
        'movie_id': range(1, n_movies + 1),
        'title': [f"{random.choice(title_prefixes)}{random.choice(title_suffixes)}"
                  for _ in range(n_movies)],
        'year': np.random.choice(range(2000, 2025), n_movies),
        'genre': np.random.choice(genres, n_movies),
        'rating': np.round(np.random.beta(7, 2, n_movies) * 10, 1),  # 评分集中在6-9分
        'box_office': np.random.lognormal(12, 2, n_movies),  # 票房数据（万元）
        'duration': np.random.randint(80, 180, n_movies),  # 片长（分钟）
        'director': [f"导演{random.randint(1, 100)}" for _ in range(n_movies)],
    }

    df = pd.DataFrame(data)

    # 添加一些缺失值模拟真实场景
    missing_indices = np.random.choice(df.index, size=int(n_movies * 0.05), replace=False)
    df.loc[missing_indices[:len(missing_indices)//2], 'rating'] = np.nan
    df.loc[missing_indices[len(missing_indices)//2:], 'box_office'] = np.nan

    return df


def save_sample_data(output_path='../data/movies.csv', n_movies=500):
    """
    生成并保存示例数据到CSV文件

    参数:
        output_path: 输出文件路径
        n_movies: 电影数量
    """
    df = generate_movie_data(n_movies)
    df.to_csv(output_path, index=False, encoding='utf-8-sig')
    print(f"已生成 {n_movies} 部电影数据，保存至: {output_path}")
    return df


if __name__ == '__main__':
    # 测试数据生成
    df = save_sample_data('../data/movies.csv')
    print("\n数据预览:")
    print(df.head(10))
    print(f"\n数据形状: {df.shape}")
    print(f"\n数据统计:\n{df.describe()}")
