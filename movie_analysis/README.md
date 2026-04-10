# 电影数据探索分析与可视化项目

一个简洁清晰的电影数据分析项目，使用 Python + Pandas + Matplotlib/Seaborn 实现数据加载、清洗、分析和可视化。

## 项目结构

```
movie_analysis/
├── data/                   # 数据文件目录
│   └── movies.csv         # 电影数据文件
├── output/                 # 输出图表目录
│   ├── year_trend.png     # 年份趋势图
│   ├── rating_distribution.png  # 评分分布图
│   ├── boxoffice_rating.png     # 票房与评分关系图
│   └── genre_distribution.png   # 类型分布图
├── src/                    # 源代码目录
│   ├── data_generator.py  # 数据生成模块
│   ├── data_loader.py     # 数据加载与清洗模块
│   └── visualizations.py  # 可视化模块
├── main.py                # 主程序入口
└── README.md              # 项目说明文档
```

## 功能特性

1. **数据生成**: 自动生成500部模拟电影数据
2. **数据清洗**: 处理缺失值、异常值，数据类型转换
3. **年份趋势分析**: 展示各年份电影数量变化趋势
4. **评分分布分析**: 统计电影评分的分布情况
5. **票房与评分关系**: 分析票房与评分之间的相关性
6. **类型统计**: 展示各类型电影的占比情况

## 环境要求

- Python 3.7+
- pandas
- numpy
- matplotlib
- seaborn

## 安装依赖

```bash
pip install pandas numpy matplotlib seaborn
```

## 使用方法

### 1. 运行完整分析

```bash
python main.py
```

程序将自动：
- 生成/加载电影数据
- 清洗和预处理数据
- 生成4张分析图表
- 输出数据摘要

### 2. 单独运行模块

生成数据：
```bash
python src/data_generator.py
```

加载和清洗数据：
```bash
python src/data_loader.py
```

生成可视化：
```bash
python src/visualizations.py
```

## 输出图表

### 1. 年份趋势折线图 (year_trend.png)
展示2000-2024年间每年电影数量的变化趋势。

### 2. 评分分布直方图 (rating_distribution.png)
展示电影评分的分布情况，包含平均评分标注。

### 3. 票房与评分散点图 (boxoffice_rating.png)
展示票房与评分之间的关系，包含趋势线。

### 4. 类型占比饼图 (genre_distribution.png)
展示各类型电影的占比分布。

## 数据字段说明

| 字段名 | 说明 | 类型 |
|--------|------|------|
| movie_id | 电影ID | 整数 |
| title | 电影标题 | 字符串 |
| year | 上映年份 | 整数 |
| genre | 类型 | 字符串 |
| rating | 评分 (0-10) | 浮点数 |
| box_office | 票房 (万元) | 浮点数 |
| duration | 片长 (分钟) | 整数 |
| director | 导演 | 字符串 |

## 运行示例

```
============================================================
电影数据探索分析与可视化系统
============================================================

正在加载数据: data/movies.csv
成功加载数据: 500 条记录

开始数据清洗...
- 删除重复记录: 0 条
- 评分缺失值用中位数 8.1 填充
- 票房缺失值用均值 485623.45 填充

清洗完成: 原始 500 条 -> 清洗后 500 条
处理缺失值: 25 个 -> 0 个

==================================================
电影数据摘要
==================================================
总记录数: 500
年份范围: 2000 - 2024
平均评分: 7.85
最高评分: 9.8
最低评分: 2.1
平均票房: 48.56亿元
类型数量: 10
==================================================

开始生成可视化图表...
图表已保存: output/year_trend.png
图表已保存: output/rating_distribution.png
图表已保存: output/boxoffice_rating.png
图表已保存: output/genre_distribution.png

所有图表已生成，保存在: output/

============================================================
分析完成！
图表文件保存在: D:/movie_analysis/output/
============================================================
```

## 兼容性

- ✅ Windows
- ✅ macOS
- ✅ Linux

## 许可证

MIT License
