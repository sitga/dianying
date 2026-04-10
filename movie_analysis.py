#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
电影数据探索分析与可视化项目
核心功能：数据加载、清洗、年份趋势分析、评分分布、票房与评分关系、类型统计
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import warnings

warnings.filterwarnings('ignore')

CHINESE_FONTS = ['Microsoft YaHei', 'SimHei', 'SimSun', 'KaiTi', 'FangSong']

plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': CHINESE_FONTS,
    'axes.unicode_minus': False,
    'font.size': 11,
    'axes.titlesize': 14,
    'axes.labelsize': 12,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'legend.fontsize': 10
})

sns.set_style("whitegrid", {
    'font.family': 'sans-serif',
    'font.sans-serif': CHINESE_FONTS
})
sns.set_palette("viridis")

def setup_chinese_font():
    for font in CHINESE_FONTS:
        plt.rcParams['font.sans-serif'] = [font] + plt.rcParams['font.sans-serif']

class MovieAnalyzer:
    def __init__(self, data_path='movies.csv', output_dir='output'):
        self.data_path = data_path
        self.output_dir = output_dir
        self.df = None
        self.df_clean = None
        
        setup_chinese_font()
        os.makedirs(output_dir, exist_ok=True)
        print("=" * 60)
        print("电影数据探索分析与可视化工具")
        print("=" * 60)
    
    def load_data(self):
        print("\n[1/6] 正在加载数据...")
        try:
            self.df = pd.read_csv(self.data_path, encoding='utf-8')
            print(f"[OK] 数据加载成功，共 {len(self.df)} 条记录")
            print(f"[OK] 数据字段: {', '.join(self.df.columns.tolist())}")
        except Exception as e:
            print(f"[ERROR] 数据加载失败: {e}")
            raise
    
    def clean_data(self):
        print("\n[2/6] 正在清洗数据...")
        self.df_clean = self.df.copy()
        
        initial_count = len(self.df_clean)
        self.df_clean = self.df_clean.dropna(subset=['title', 'year', 'rating', 'genre'])
        drop_count = initial_count - len(self.df_clean)
        
        self.df_clean['year'] = self.df_clean['year'].astype(int)
        self.df_clean['rating'] = pd.to_numeric(self.df_clean['rating'], errors='coerce')
        
        if 'gross' in self.df_clean.columns:
            self.df_clean['gross'] = pd.to_numeric(self.df_clean['gross'], errors='coerce')
            self.df_clean = self.df_clean.dropna(subset=['gross'])
        
        self.df_clean = self.df_clean.drop_duplicates(subset=['title'])
        
        print(f"[OK] 清洗完成，保留 {len(self.df_clean)} 条有效记录")
        print(f"[OK] 删除 {drop_count} 条不完整记录")
        print(f"[OK] 年份范围: {self.df_clean['year'].min()} - {self.df_clean['year'].max()}")
    
    def analyze_year_trend(self):
        print("\n[3/6] 正在分析年份趋势...")
        
        year_counts = self.df_clean['year'].value_counts().sort_index()
        avg_rating_by_year = self.df_clean.groupby('year')['rating'].mean()
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
        
        sns.lineplot(x=year_counts.index, y=year_counts.values, 
                    marker='o', linewidth=2.5, color='#2E86AB', ax=ax1)
        ax1.set_title('电影数量年份趋势', fontsize=14, pad=15)
        ax1.set_xlabel('年份', fontsize=12)
        ax1.set_ylabel('电影数量', fontsize=12)
        ax1.grid(True, alpha=0.3)
        
        for x, y in zip(year_counts.index, year_counts.values):
            if y == year_counts.max() or y == year_counts.min():
                ax1.annotate(f'{y}', (x, y), textcoords="offset points", 
                           xytext=(0,10), ha='center')
        
        sns.lineplot(x=avg_rating_by_year.index, y=avg_rating_by_year.values, 
                    marker='s', linewidth=2.5, color='#A23B72', ax=ax2)
        ax2.set_title('平均评分年份趋势', fontsize=14, pad=15)
        ax2.set_xlabel('年份', fontsize=12)
        ax2.set_ylabel('平均评分', fontsize=12)
        ax2.grid(True, alpha=0.3)
        ax2.set_ylim(0, 10)
        
        plt.tight_layout()
        output_path = os.path.join(self.output_dir, 'year_trend.png')
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"[OK] 年份趋势图已保存: {output_path}")
    
    def analyze_rating_distribution(self):
        print("\n[4/6] 正在分析评分分布...")
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        sns.histplot(data=self.df_clean, x='rating', bins=20, kde=True, 
                    color='#F18F01', edgecolor='white', ax=ax1)
        ax1.set_title('电影评分分布直方图', fontsize=14, pad=15)
        ax1.set_xlabel('评分', fontsize=12)
        ax1.set_ylabel('电影数量', fontsize=12)
        ax1.axvline(self.df_clean['rating'].mean(), color='red', linestyle='--', 
                   label=f'平均分: {self.df_clean["rating"].mean():.2f}')
        ax1.legend()
        
        sns.boxplot(data=self.df_clean, y='rating', color='#C73E1D', ax=ax2)
        ax2.set_title('电影评分箱线图', fontsize=14, pad=15)
        ax2.set_ylabel('评分', fontsize=12)
        
        stats_text = f'评分统计:\n均值: {self.df_clean["rating"].mean():.2f}\n'
        stats_text += f'中位数: {self.df_clean["rating"].median():.2f}\n'
        stats_text += f'标准差: {self.df_clean["rating"].std():.2f}'
        ax2.text(0.05, 0.95, stats_text, transform=ax2.transAxes, 
                fontsize=10, verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        plt.tight_layout()
        output_path = os.path.join(self.output_dir, 'rating_distribution.png')
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"[OK] 评分分布图已保存: {output_path}")
    
    def analyze_gross_rating_relation(self):
        print("\n[5/6] 正在分析票房与评分关系...")
        
        if 'gross' not in self.df_clean.columns:
            print("[INFO] 跳过票房分析（数据中无票房信息）")
            return
        
        df_valid = self.df_clean.dropna(subset=['gross', 'rating'])
        
        plt.figure(figsize=(12, 8))
        
        scatter = sns.scatterplot(data=df_valid, x='rating', y='gross', 
                                 alpha=0.6, s=100, hue='rating', 
                                 palette='viridis', edgecolor='white')
        
        sns.regplot(data=df_valid, x='rating', y='gross', scatter=False, 
                   color='red', line_kws={'linewidth': 2})
        
        plt.title('票房与评分关系散点图', fontsize=16, pad=20)
        plt.xlabel('评分', fontsize=12)
        plt.ylabel('票房 (美元)', fontsize=12)
        plt.grid(True, alpha=0.3)
        
        corr = df_valid['rating'].corr(df_valid['gross'])
        plt.text(0.05, 0.95, f'相关系数: {corr:.3f}', transform=plt.gca().transAxes, 
                fontsize=12, verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
        
        plt.tight_layout()
        output_path = os.path.join(self.output_dir, 'gross_rating_scatter.png')
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"[OK] 票房散点图已保存: {output_path}")
    
    def analyze_genre_statistics(self):
        print("\n[6/6] 正在分析类型统计...")
        
        df_exploded = self.df_clean.assign(genre=self.df_clean['genre'].str.split(',')).explode('genre')
        df_exploded['genre'] = df_exploded['genre'].str.strip()
        genre_counts = df_exploded['genre'].value_counts().head(10)
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))
        
        colors = sns.color_palette('pastel')[0:len(genre_counts)]
        wedges, texts, autotexts = ax1.pie(genre_counts.values, labels=genre_counts.index,
                                          autopct='%1.1f%%', colors=colors,
                                          startangle=90)
        ax1.set_title('电影类型占比饼图', fontsize=14, pad=20)
        
        genre_rating = df_exploded.groupby('genre')['rating'].mean()
        genre_rating = genre_rating.loc[genre_counts.index].sort_values(ascending=True)
        
        bars = sns.barplot(x=genre_rating.values, y=genre_rating.index, 
                          palette='viridis', ax=ax2)
        ax2.set_title('各类型平均评分', fontsize=14, pad=20)
        ax2.set_xlabel('平均评分', fontsize=12)
        ax2.set_xlim(0, 10)
        
        for i, v in enumerate(genre_rating.values):
            ax2.text(v + 0.1, i, f'{v:.2f}', va='center')
        
        plt.tight_layout()
        output_path = os.path.join(self.output_dir, 'genre_statistics.png')
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"[OK] 类型统计图已保存: {output_path}")
    
    def print_summary(self):
        print("\n" + "=" * 60)
        print("数据摘要")
        print("=" * 60)
        print(f"总电影数: {len(self.df_clean)}")
        print(f"年份跨度: {self.df_clean['year'].min()} - {self.df_clean['year'].max()}")
        print(f"平均评分: {self.df_clean['rating'].mean():.2f}")
        print(f"评分中位数: {self.df_clean['rating'].median():.2f}")
        if 'gross' in self.df_clean.columns:
            print(f"总票房: ${self.df_clean['gross'].sum():,.0f}")
            print(f"平均票房: ${self.df_clean['gross'].mean():,.0f}")
        
        print("\n类型分布:")
        genre_series = self.df_clean['genre'].str.split(',').explode().str.strip()
        for genre, count in genre_series.value_counts().head(5).items():
            print(f"  {genre}: {count} 部")
        
        print("\n" + "=" * 60)
        print(f"[OK] 所有分析完成！图表已保存至 '{self.output_dir}' 目录")
        print("=" * 60)
    
    def run(self):
        self.load_data()
        self.clean_data()
        self.analyze_year_trend()
        self.analyze_rating_distribution()
        self.analyze_gross_rating_relation()
        self.analyze_genre_statistics()
        self.print_summary()

def main():
    analyzer = MovieAnalyzer()
    analyzer.run()

if __name__ == '__main__':
    main()
