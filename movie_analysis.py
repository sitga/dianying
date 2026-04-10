import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.font_manager import FontProperties
import seaborn as sns
import os
import platform
import warnings
warnings.filterwarnings('ignore')

def setup_chinese_font():
    system = platform.system()
    
    if system == 'Windows':
        font_paths = [
            'C:/Windows/Fonts/msyh.ttc',
            'C:/Windows/Fonts/simhei.ttf',
            'C:/Windows/Fonts/simsun.ttc',
        ]
        font_names = ['Microsoft YaHei', 'SimHei', 'SimSun']
    elif system == 'Darwin':
        font_paths = [
            '/System/Library/Fonts/PingFang.ttc',
            '/Library/Fonts/Arial Unicode.ttf',
        ]
        font_names = ['PingFang SC', 'Arial Unicode MS']
    else:
        font_paths = [
            '/usr/share/fonts/truetype/wqy/wqy-microhei.ttc',
            '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
        ]
        font_names = ['WenQuanYi Micro Hei', 'Noto Sans CJK SC']
    
    font_prop = None
    for font_path in font_paths:
        if os.path.exists(font_path):
            try:
                font_prop = FontProperties(fname=font_path)
                fm.fontManager.addfont(font_path)
                plt.rcParams['font.family'] = font_prop.get_name()
                break
            except:
                continue
    
    if font_prop is None:
        for font_name in font_names:
            try:
                font_path = fm.findfont(font_name)
                if 'DejaVu' not in font_path:
                    font_prop = FontProperties(fname=font_path)
                    fm.fontManager.addfont(font_path)
                    plt.rcParams['font.family'] = font_prop.get_name()
                    break
            except:
                continue
    
    plt.rcParams['axes.unicode_minus'] = False
    
    if font_prop:
        print(f"系统: {system}, 使用字体: {font_prop.get_name()}")
        return font_prop
    else:
        print(f"警告: 未找到中文字体，图表可能显示乱码")
        return None

chinese_font = setup_chinese_font()

sns.set_style("whitegrid")
sns.set_palette("husl")

class MovieDataAnalyzer:
    def __init__(self, data_path):
        self.data_path = data_path
        self.df = None
        self.output_dir = "output"
        
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def load_data(self):
        print("=" * 50)
        print("正在加载电影数据...")
        self.df = pd.read_csv(self.data_path, encoding='utf-8')
        print(f"成功加载 {len(self.df)} 条电影数据")
        return self
    
    def clean_data(self):
        print("=" * 50)
        print("正在进行数据清洗...")
        
        print(f"原始数据行数: {len(self.df)}")
        
        self.df = self.df.drop_duplicates(subset=['电影名称', '年份'], keep='first')
        print(f"去重后数据行数: {len(self.df)}")
        
        self.df['评分'] = pd.to_numeric(self.df['评分'], errors='coerce')
        self.df['票房(万美元)'] = pd.to_numeric(self.df['票房(万美元)'], errors='coerce')
        
        self.df = self.df.dropna(subset=['评分', '票房(万美元)'])
        print(f"清洗后数据行数: {len(self.df)}")
        
        print("\n数据基本信息:")
        print(self.df.info())
        print("\n数据统计摘要:")
        print(self.df.describe())
        
        return self
    
    def analyze_year_trend(self):
        print("=" * 50)
        print("正在分析电影年份趋势...")
        
        year_counts = self.df['年份'].value_counts().sort_index()
        
        plt.figure(figsize=(12, 6))
        plt.plot(year_counts.index, year_counts.values, 
                 marker='o', linewidth=2, markersize=6, color='#3498db')
        plt.fill_between(year_counts.index, year_counts.values, alpha=0.3, color='#3498db')
        
        plt.title('电影年份趋势分析', fontsize=16, fontweight='bold', pad=15, fontproperties=chinese_font)
        plt.xlabel('年份', fontsize=12, fontproperties=chinese_font)
        plt.ylabel('电影数量', fontsize=12, fontproperties=chinese_font)
        plt.grid(True, alpha=0.3)
        
        for i, (year, count) in enumerate(zip(year_counts.index, year_counts.values)):
            if i % 3 == 0:
                plt.annotate(str(count), (year, count), 
                           textcoords="offset points", xytext=(0, 8),
                           ha='center', fontsize=8)
        
        plt.tight_layout()
        output_path = os.path.join(self.output_dir, 'year_trend.png')
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"年份趋势图已保存: {output_path}")
        
        return self
    
    def analyze_rating_distribution(self):
        print("=" * 50)
        print("正在分析评分分布...")
        
        plt.figure(figsize=(10, 6))
        
        n, bins, patches = plt.hist(self.df['评分'], bins=20, 
                                     color='#e74c3c', alpha=0.7, 
                                     edgecolor='white', linewidth=1.2)
        
        for i, patch in enumerate(patches):
            if bins[i] >= 8.5:
                patch.set_facecolor('#27ae60')
            elif bins[i] >= 7.5:
                patch.set_facecolor('#f39c12')
            else:
                patch.set_facecolor('#e74c3c')
        
        plt.axvline(self.df['评分'].mean(), color='#2c3e50', 
                   linestyle='--', linewidth=2, label=f'平均分: {self.df["评分"].mean():.2f}')
        
        plt.title('电影评分分布直方图', fontsize=16, fontweight='bold', pad=15, fontproperties=chinese_font)
        plt.xlabel('评分', fontsize=12, fontproperties=chinese_font)
        plt.ylabel('电影数量', fontsize=12, fontproperties=chinese_font)
        plt.legend(fontsize=10, prop=chinese_font)
        plt.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        output_path = os.path.join(self.output_dir, 'rating_distribution.png')
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"评分分布图已保存: {output_path}")
        
        return self
    
    def analyze_revenue_rating_relation(self):
        print("=" * 50)
        print("正在分析票房与评分关系...")
        
        plt.figure(figsize=(12, 7))
        
        scatter = plt.scatter(self.df['评分'], self.df['票房(万美元)'], 
                             c=self.df['年份'], cmap='viridis', 
                             alpha=0.6, s=80, edgecolors='white', linewidth=0.5)
        
        cbar = plt.colorbar(scatter)
        cbar.set_label('年份', fontsize=11, fontproperties=chinese_font)
        
        z = np.polyfit(self.df['评分'], self.df['票房(万美元)'], 1)
        p = np.poly1d(z)
        x_line = np.linspace(self.df['评分'].min(), self.df['评分'].max(), 100)
        plt.plot(x_line, p(x_line), "r--", alpha=0.8, linewidth=2, label='趋势线')
        
        plt.title('票房与评分关系散点图', fontsize=16, fontweight='bold', pad=15, fontproperties=chinese_font)
        plt.xlabel('评分', fontsize=12, fontproperties=chinese_font)
        plt.ylabel('票房 (万美元)', fontsize=12, fontproperties=chinese_font)
        plt.legend(fontsize=10, prop=chinese_font)
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        output_path = os.path.join(self.output_dir, 'revenue_rating_scatter.png')
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"票房评分关系图已保存: {output_path}")
        
        correlation = self.df['评分'].corr(self.df['票房(万美元)'])
        print(f"评分与票房相关系数: {correlation:.4f}")
        
        return self
    
    def analyze_genre_distribution(self):
        print("=" * 50)
        print("正在分析电影类型分布...")
        
        genre_counts = self.df['类型'].value_counts()
        
        plt.figure(figsize=(10, 8))
        
        colors = plt.cm.Set3(range(len(genre_counts)))
        
        wedges, texts, autotexts = plt.pie(genre_counts.values, 
                                           labels=genre_counts.index,
                                           autopct='%1.1f%%',
                                           colors=colors,
                                           startangle=90,
                                           explode=[0.02] * len(genre_counts),
                                           shadow=True,
                                           textprops={'fontproperties': chinese_font})
        
        for autotext in autotexts:
            autotext.set_fontsize(10)
            autotext.set_fontweight('bold')
        
        for text in texts:
            text.set_fontsize(11)
        
        plt.title('电影类型占比饼图', fontsize=16, fontweight='bold', pad=15, fontproperties=chinese_font)
        
        plt.legend(wedges, [f'{genre}: {count}部' for genre, count in zip(genre_counts.index, genre_counts.values)],
                  title="电影类型", loc="center left", bbox_to_anchor=(1, 0, 0.5, 1), prop=chinese_font)
        
        plt.tight_layout()
        output_path = os.path.join(self.output_dir, 'genre_pie.png')
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        plt.close()
        print(f"类型分布图已保存: {output_path}")
        
        print("\n各类型电影数量:")
        for genre, count in genre_counts.items():
            print(f"  {genre}: {count}部")
        
        return self
    
    def generate_summary(self):
        print("=" * 50)
        print("数据分析摘要报告")
        print("=" * 50)
        
        print(f"\n数据集概况:")
        print(f"  总电影数量: {len(self.df)}部")
        print(f"  年份范围: {self.df['年份'].min()} - {self.df['年份'].max()}")
        print(f"  评分范围: {self.df['评分'].min():.1f} - {self.df['评分'].max():.1f}")
        print(f"  平均评分: {self.df['评分'].mean():.2f}")
        print(f"  平均票房: {self.df['票房(万美元)'].mean():,.0f}万美元")
        
        top_movies = self.df.nlargest(5, '评分')[['电影名称', '年份', '评分', '票房(万美元)']]
        print(f"\n评分TOP5电影:")
        for idx, row in top_movies.iterrows():
            print(f"  {row['电影名称']} ({row['年份']}) - 评分:{row['评分']} - 票房:{row['票房(万美元)']:,}万美元")
        
        top_revenue = self.df.nlargest(5, '票房(万美元)')[['电影名称', '年份', '评分', '票房(万美元)']]
        print(f"\n票房TOP5电影:")
        for idx, row in top_revenue.iterrows():
            print(f"  {row['电影名称']} ({row['年份']}) - 票房:{row['票房(万美元)']:,}万美元 - 评分:{row['评分']}")
        
        print("\n" + "=" * 50)
        print(f"所有图表已保存到 '{self.output_dir}' 目录")
        print("=" * 50)
        
        return self

import numpy as np

def main():
    data_path = os.path.join('data', 'movies.csv')
    
    analyzer = MovieDataAnalyzer(data_path)
    
    analyzer.load_data()
    analyzer.clean_data()
    analyzer.analyze_year_trend()
    analyzer.analyze_rating_distribution()
    analyzer.analyze_revenue_rating_relation()
    analyzer.analyze_genre_distribution()
    analyzer.generate_summary()
    
    print("\n分析完成!")

if __name__ == "__main__":
    main()
