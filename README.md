# 🚀 Auto Catalog Generator (自动化 B2B 产品画册生成系统)

一款基于 Python 开发的自动化工具。旨在解决传统外贸/B2B 企业产品画册（Catalog）人工排版耗时长、更新迭代慢的业务痛点。
通过该系统，运营人员只需维护一份常规的 Excel 表格，即可在几秒内一键生成带有精美排版、自动分类的专业级 PDF 宣传册。

## ✨ 核心功能与亮点

- 📊 **Excel 驱动渲染**: 使用 `Pandas` 自动解析 `.xlsx` 格式的商品数据，支持按产品大类（Category）自动聚类分组。
- 🎨 **杂志级版式排版**: 基于 `Jinja2` 与原生 HTML/CSS 设计了流式多页布局（Float-Grid）。包含封面几何切角设计、双图文公司简介、以及严谨的防止产品卡片断裂（`page-break-inside: avoid`）打印规则。
- 🛡️ **Base64 图片内嵌防丢**: 深度解决了底层渲染引擎跨平台解析本地图片路径报错的技术难点，通过 Python 脚本将图片动态转码为 `Base64` 数据流硬编码注入 HTML，确保 PDF 100% 完美渲染。
- ⚙️ **灵活的扩展页**: 模板集成了封面、公司简介、产品矩阵、资质证书（Certificate）与展会风采（Exhibition）等标准外贸 B2B 宣传册要素。

## 🛠️ 技术栈

- **Python 3.8+**
- **Pandas** (数据清洗与结构化)
- **Jinja2** (HTML 动态模板引擎)
- **WeasyPrint** (高性能 HTML 到 PDF 渲染引擎)
- **GTK3** (Windows 环境下图形渲染底层依赖)

## 📁 目录结构推荐

为了保护隐私与规范运行，请确保您的项目遵循以下结构：

```text
Auto-Catalog-Generator/
├── generate_catalog.py       # 核心生成脚本
├── requirements.txt          # Python 依赖清单
├── README.md                 # 项目说明文档
├── data/
│   └── mock_products.xlsx    # 产品数据表 (测试用虚拟数据)
└── assets/                   # 静态素材文件夹
    ├── cover_bg.jpg          # 封面大楼背景
    ├── logo.png              # 公司 Logo
    ├── profile_1.jpg         # 简介图片1
    ├── profile_2.jpg         # 简介图片2
    ├── qrcode.png            # 封底二维码
    ├── certificate.png       # 证书图片
    ├── ex1.png ... ex4.png   # 展会照片
    └── product_images/       # [子目录] 用于存放所有产品配图