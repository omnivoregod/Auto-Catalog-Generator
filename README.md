# 🚀 Auto Catalog Generator (Automated B2B Product Catalog Generator)

A Python-based automation tool designed to address the pain points of traditional foreign trade/B2B enterprises: time-consuming manual catalog layout and slow iteration. With this system, operators only need to maintain a regular Excel sheet, and within seconds, they can generate a professional-grade PDF brochure featuring sophisticated layouts and automatic categorization.

## ✨ Core Features & Highlights

- 📊 **Excel-Driven Rendering**: Uses `Pandas` to automatically parse `.xlsx` product data, supporting automatic grouping by product category.
- 🎨 **Magazine-Style Layout**: Employs `Jinja2` along with native HTML/CSS to design a flowing multi-page layout (Float-Grid). Includes geometric cut‑corner cover design, a dual‑image company introduction, and strict print rules to prevent product card breaks (`page-break-inside: avoid`).
- 🛡️ **Base64 Image Embedding for Reliability**: Solves the technical challenge of cross‑platform local image path resolution errors in the rendering engine. Python scripts dynamically convert images to `Base64` data streams and hard‑code them into the HTML, ensuring 100% perfect PDF rendering.
- ⚙️ **Flexible Expandable Sections**: The template integrates standard foreign trade B2B brochure elements such as cover, company profile, product matrix, certificates, and exhibition highlights.

## 🛠️ Technology Stack

- **Python 3.8+**
- **Pandas** (data cleaning and structuring)
- **Jinja2** (dynamic HTML templating engine)
- **WeasyPrint** (high‑performance HTML to PDF rendering engine)
- **GTK3** (graphics rendering dependency on Windows)

## 📁 Recommended Directory Structure

To protect privacy and ensure consistent operation, please follow the structure below:

```text
Auto-Catalog-Generator/
├── generate_catalog.py       # Core generation script
├── requirements.txt          # Python dependencies list
├── README.md                 # Project documentation
├── data/
│   └── mock_products.xlsx    # Product data sheet (test mock data)
└── assets/                   # Static assets folder
    ├── cover_bg.jpg          # Cover building background
    ├── logo.png              # Company logo
    ├── profile_1.jpg         # Introduction image 1
    ├── profile_2.jpg         # Introduction image 2
    ├── qrcode.png            # Back cover QR code
    ├── certificate.png       # Certificate image
    ├── ex1.png ... ex4.png   # Exhibition photos
    └── product_images/       # [Subdirectory] for all product images