"""
电影数据探索分析与可视化项目
主程序入口

使用方法:
    python main.py

功能:
    1. 生成/加载电影数据
    2. 数据清洗与预处理
    3. 生成分析图表:
       - 年份趋势折线图
       - 评分分布直方图
       - 票房与评分散点图
       - 类型占比饼图
    4. 输出数据摘要
"""
import os
import sys

# 添加src目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.data_generator import generate_movie_data, save_sample_data
from src.data_loader import load_data, clean_data, get_data_summary, print_summary
from src.visualizations import generate_all_visualizations


def main():
    """主函数"""
    print("="*60)
    print("电影数据探索分析与可视化系统")
    print("="*60)

    # 数据文件路径
    data_file = 'data/movies.csv'
    output_dir = 'output'

    # 检查数据文件是否存在
    if not os.path.exists(data_file):
        print(f"\n数据文件不存在，正在生成示例数据...")
        os.makedirs('data', exist_ok=True)
        save_sample_data(data_file, n_movies=500)

    # 加载数据
    print(f"\n正在加载数据: {data_file}")
    df_raw = load_data(data_file)

    if df_raw is None:
        print("数据加载失败，程序退出")
        return

    # 数据清洗
    df_clean = clean_data(df_raw)

    if df_clean is None:
        print("数据清洗失败，程序退出")
        return

    # 打印数据摘要
    summary = get_data_summary(df_clean)
    print_summary(summary)

    # 生成可视化图表
    generate_all_visualizations(df_clean, output_dir)

    print("\n" + "="*60)
    print("分析完成！")
    print(f"图表文件保存在: {os.path.abspath(output_dir)}/")
    print("="*60)


if __name__ == '__main__':
    main()
