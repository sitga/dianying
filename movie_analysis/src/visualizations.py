"""
数据可视化模块
包含所有图表生成函数
"""
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

# 设置中文字体支持 - 尝试多种中文字体
def set_chinese_font():
    """设置中文字体，尝试多种字体"""
    import matplotlib.font_manager as fm

    # 尝试的中文字体列表（优先使用常见中文字体）
    chinese_fonts = ['Microsoft YaHei', 'SimHei', 'SimSun', 'FangSong',
                     'KaiTi', 'Arial Unicode MS', 'WenQuanYi Micro Hei']

    # 获取所有可用字体文件路径
    font_paths = [f.fname for f in fm.fontManager.ttflist]
    font_names = [f.name for f in fm.fontManager.ttflist]

    for font in chinese_fonts:
        if font in font_names:
            plt.rcParams['font.sans-serif'] = [font]
            plt.rcParams['axes.unicode_minus'] = False
            return font

    # 如果没有找到中文字体，使用默认字体并打印警告
    print("警告: 未找到中文字体，图表中的中文可能显示为方框")
    plt.rcParams['axes.unicode_minus'] = False
    return None

# 设置统一的图表风格（在设置字体之前）
sns.set_style("whitegrid")

# 设置中文字体（必须在设置style之后）
set_chinese_font()

# 统一配色方案
COLORS = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6',
          '#1abc9c', '#34495e', '#e67e22', '#95a5a6', '#d35400']


def save_figure(fig, output_path, dpi=150):
    """
    保存图表到文件

    参数:
        fig: matplotlib figure对象
        output_path: 输出路径
        dpi: 分辨率
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    fig.savefig(output_path, dpi=dpi, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    print(f"图表已保存: {output_path}")
    plt.close(fig)


def plot_year_trend(df, output_path='../output/year_trend.png'):
    """
    绘制电影年份趋势折线图

    参数:
        df: DataFrame
        output_path: 输出路径
    """
    if df is None or 'year' not in df.columns:
        print("错误: 数据缺少年份列")
        return

    # 按年份统计电影数量
    year_counts = df['year'].value_counts().sort_index()

    fig, ax = plt.subplots(figsize=(12, 6))

    # 绘制折线图
    ax.plot(year_counts.index, year_counts.values,
            marker='o', linewidth=2.5, markersize=6,
            color=COLORS[0], markerfacecolor='white',
            markeredgewidth=2, markeredgecolor=COLORS[0])

    # 填充区域
    ax.fill_between(year_counts.index, year_counts.values,
                    alpha=0.3, color=COLORS[0])

    # 设置标题和标签
    ax.set_title('电影年份趋势分析', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('年份', fontsize=12)
    ax.set_ylabel('电影数量', fontsize=12)

    # 设置网格
    ax.grid(True, alpha=0.3, linestyle='--')

    # 设置x轴刻度
    ax.set_xticks(range(int(year_counts.index.min()),
                        int(year_counts.index.max()) + 1, 2))
    plt.xticks(rotation=45)

    plt.tight_layout()
    save_figure(fig, output_path)


def plot_rating_distribution(df, output_path='../output/rating_distribution.png'):
    """
    绘制评分分布直方图

    参数:
        df: DataFrame
        output_path: 输出路径
    """
    if df is None or 'rating' not in df.columns:
        print("错误: 数据缺少评分列")
        return

    fig, ax = plt.subplots(figsize=(10, 6))

    # 绘制直方图
    n, bins, patches = ax.hist(df['rating'], bins=20, color=COLORS[1],
                               alpha=0.7, edgecolor='white', linewidth=1.2)

    # 添加均值线
    mean_rating = df['rating'].mean()
    ax.axvline(mean_rating, color=COLORS[4], linestyle='--',
               linewidth=2, label=f'平均评分: {mean_rating:.2f}')

    # 设置标题和标签
    ax.set_title('电影评分分布', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('评分', fontsize=12)
    ax.set_ylabel('电影数量', fontsize=12)

    # 设置x轴范围
    ax.set_xlim(0, 10)

    # 添加图例
    ax.legend(loc='upper left', fontsize=10)

    # 设置网格
    ax.grid(True, alpha=0.3, axis='y', linestyle='--')

    plt.tight_layout()
    save_figure(fig, output_path)


def plot_boxoffice_rating_scatter(df, output_path='../output/boxoffice_rating.png'):
    """
    绘制票房与评分关系散点图

    参数:
        df: DataFrame
        output_path: 输出路径
    """
    if df is None or 'rating' not in df.columns or 'box_office_yi' not in df.columns:
        print("错误: 数据缺少必要列")
        return

    fig, ax = plt.subplots(figsize=(10, 6))

    # 绘制散点图
    scatter = ax.scatter(df['rating'], df['box_office_yi'],
                        alpha=0.6, s=80, c=COLORS[2],
                        edgecolors='white', linewidth=0.5)

    # 添加趋势线
    z = pd.Series(df['box_office_yi']).rolling(window=50, min_periods=1).mean()
    sorted_indices = df['rating'].argsort()
    ax.plot(df['rating'].iloc[sorted_indices], z.iloc[sorted_indices],
            color=COLORS[4], linewidth=2, label='趋势')

    # 设置标题和标签
    ax.set_title('票房与评分关系分析', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('评分', fontsize=12)
    ax.set_ylabel('票房 (亿元)', fontsize=12)

    # 设置x轴范围
    ax.set_xlim(0, 10)

    # 添加图例
    ax.legend(loc='upper left', fontsize=10)

    # 设置网格
    ax.grid(True, alpha=0.3, linestyle='--')

    plt.tight_layout()
    save_figure(fig, output_path)


def plot_genre_pie(df, output_path='../output/genre_distribution.png'):
    """
    绘制类型占比饼图

    参数:
        df: DataFrame
        output_path: 输出路径
    """
    if df is None or 'genre' not in df.columns:
        print("错误: 数据缺少类型列")
        return

    # 统计各类型数量
    genre_counts = df['genre'].value_counts()

    fig, ax = plt.subplots(figsize=(10, 8))

    # 绘制饼图
    wedges, texts, autotexts = ax.pie(genre_counts.values,
                                       labels=genre_counts.index,
                                       autopct='%1.1f%%',
                                       startangle=90,
                                       colors=COLORS[:len(genre_counts)],
                                       explode=[0.02] * len(genre_counts),
                                       shadow=False,
                                       textprops={'fontsize': 11})

    # 设置百分比文字样式
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(10)

    # 设置标题
    ax.set_title('电影类型分布', fontsize=16, fontweight='bold', pad=20)

    plt.tight_layout()
    save_figure(fig, output_path)


def generate_all_visualizations(df, output_dir='../output'):
    """
    生成所有可视化图表

    参数:
        df: DataFrame
        output_dir: 输出目录
    """
    print("\n开始生成可视化图表...")

    os.makedirs(output_dir, exist_ok=True)

    plot_year_trend(df, os.path.join(output_dir, 'year_trend.png'))
    plot_rating_distribution(df, os.path.join(output_dir, 'rating_distribution.png'))
    plot_boxoffice_rating_scatter(df, os.path.join(output_dir, 'boxoffice_rating.png'))
    plot_genre_pie(df, os.path.join(output_dir, 'genre_distribution.png'))

    print(f"\n所有图表已生成，保存在: {output_dir}/")


if __name__ == '__main__':
    # 测试可视化
    from data_loader import load_data, clean_data

    df = load_data('../data/movies.csv')
    df_clean = clean_data(df)

    if df_clean is not None:
        generate_all_visualizations(df_clean)
