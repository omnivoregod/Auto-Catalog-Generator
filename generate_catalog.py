import os
import sys

# ==========================================
# 1. 【核心修复】必须在导入 weasyprint 之前配置 GTK3
# ==========================================
# 换回你电脑上真实路径
gtk3_path = r"E:\GTK3\GTK3-Runtime Win64\bin"

if os.path.exists(gtk3_path):
    if hasattr(os, 'add_dll_directory'):
        os.add_dll_directory(gtk3_path)
    os.environ['PATH'] = gtk3_path + ';' + os.environ['PATH']
else:
    print(f"⚠️ 严重警告: 找不到 GTK3 路径: {gtk3_path}")

# ==========================================
# 2. 导入依赖库 (严格保证在 GTK3 配置之后！)
# ==========================================
import base64
import pandas as pd
from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML
import datetime

# ==========================================
# 3. 项目配置 (适配 GitHub 标准目录)
# ==========================================
EXCEL_FILE = os.path.join('data', 'mock_products.xlsx')
OUTPUT_PDF = 'Auto_Generated_Catalog.pdf'

IMG_CONFIG = {
    'cover_bg': 'cover_bg.jpg',
    'logo': 'logo.png',
    'profile_1': 'profile_1.jpg',
    'profile_2': 'profile_2.jpg',
    'qrcode': 'qrcode.png',
    'certificate': 'certificate.png',
    'ex1': 'ex1.png',
    'ex2': 'ex2.png',
    'ex3': 'ex3.png',
    'ex4': 'ex4.png'
}


def generate_catalog():
    print("1. Initializing...")
    base_dir = os.path.dirname(os.path.abspath(__file__))

    # 优先在 assets 文件夹中寻找
    def find_image_path(filename):
        candidates = [
            os.path.join(base_dir, 'assets', filename),
            os.path.join(base_dir, filename)
        ]
        for path in candidates:
            if os.path.exists(path):
                return path
        return None

    img_data = {}
    for key, filename in IMG_CONFIG.items():
        real_path = find_image_path(filename)
        if real_path:
            try:
                ext = os.path.splitext(real_path)[1].lower().replace('.', '')
                if ext == 'jpg': ext = 'jpeg'
                with open(real_path, "rb") as f:
                    b64 = base64.b64encode(f.read()).decode('utf-8')
                    img_data[key] = f"data:image/{ext};base64,{b64}"
            except:
                img_data[key] = ""
        else:
            img_data[key] = ""

    print("2. Reading Product Data from Excel...")
    try:
        df = pd.read_excel(EXCEL_FILE, keep_default_na=False)

        # 【核心修正】：自动映射 Excel 表头，适配用户习惯
        df.rename(columns={
            'Name': 'Product Name',
            'Image': 'Image_Path',
            'Descriptio': 'Description'
        }, inplace=True)

    except Exception as e:
        print(f"❌ Failed to read Excel: {e}")
        return

    products_by_category = {}
    for index, row in df.iterrows():
        raw_cat = str(row.get('Category', '')).strip()
        if not raw_cat: continue
        if raw_cat not in products_by_category:
            products_by_category[raw_cat] = []
        products_by_category[raw_cat].append(row.to_dict())

    # ==========================================
    # 3. HTML 模板 (已全面脱敏，不含任何真实公司信息)
    # ==========================================
    html_template_string = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            * { box-sizing: border-box; }
            @page { size: A4; margin: 0; }
            body { font-family: 'Helvetica', 'Arial', sans-serif; margin: 0; padding: 0; color: #333; }

            .full-page { 
                width: 100%; height: 297mm; 
                position: relative; overflow: hidden; page-break-after: always; 
            }

            /* Cover */
            .cover { background-color: #5dade2; color: white; }
            .cover-bg { position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; z-index: 1; opacity: 0.5; }
            .cover-overlay { 
                position: absolute; top: 0; left: 0; width: 100%; height: 100%; 
                background: linear-gradient(115deg, #5dade2 0%, #5dade2 55%, rgba(93,173,226,0.3) 55.5%); 
                z-index: 2; 
            }
            .cover-content { position: absolute; top: 0; left: 0; width: 100%; height: 100%; z-index: 3; padding: 80px 50px; }
            .cover-logo { height: 60px; margin-bottom: 80px; display: block; filter: brightness(0) invert(1); }
            .cover-year { font-size: 70px; font-weight: bold; margin-bottom: 20px; color: #fff; opacity: 0.9; }
            .cover h1 { font-size: 50px; line-height: 1.1; margin: 0 0 30px 0; font-weight: 800; }
            .cover-line { width: 100px; height: 8px; background: white; margin-bottom: 40px; }
            .cover-sub { font-size: 24px; text-transform: uppercase; letter-spacing: 2px; opacity: 0.9; }

            /* Profile */
            .profile { padding: 50px 60px; background: #fff; }
            .page-title { font-size: 32px; color: #2e86c1; font-weight: bold; border-left: 10px solid #5dade2; padding-left: 20px; margin-bottom: 30px; }
            .profile p { font-size: 15px; line-height: 1.6; text-align: justify; margin-bottom: 15px; }
            .highlight { color: #2e86c1; font-weight: bold; }
            .profile-gallery { display: flex; justify-content: space-between; gap: 20px; height: 240px; margin: 20px 0; }
            .profile-gallery img { width: 48%; height: 100%; object-fit: cover; border-radius: 4px; }

            /* Catalog */
            .catalog-page { padding: 40px; page-break-before: always; }
            .cat-header { background: linear-gradient(90deg, #5dade2 0%, #85c1e9 100%); color: white; padding: 12px 20px; font-size: 20px; font-weight: bold; margin-bottom: 25px; border-radius: 4px; }
            .grid { width: 100%; }
            .card { width: 48%; float: left; border: 1px solid #eee; background: #fff; margin-bottom: 20px; page-break-inside: avoid; border-radius: 4px; overflow: hidden; }
            .card:nth-child(even) { float: right; }
            .grid::after { content: ""; display: table; clear: both; }
            .card-img-box { width: 100%; height: 200px; display: flex; align-items: center; justify-content: center; background: #f9f9f9; }
            .card-img { max-width: 90%; max-height: 90%; object-fit: contain; }
            .card-body { padding: 12px; }
            .p-name { font-size: 14px; font-weight: bold; color: #222; }
            .p-sub { font-size: 10px; color: #5dade2; font-weight: bold; text-transform: uppercase; }
            .p-desc { font-size: 12px; color: #666; line-height: 1.3; }

            /* Certificate */
            .cert-page { text-align: center; padding: 40px; }
            .cert-title { font-size: 36px; font-weight: bold; letter-spacing: 2px; color: #2e86c1; }
            .diamonds { display: flex; justify-content: center; gap: 10px; margin: 20px 0; }
            .diamond { width: 10px; height: 10px; border: 2px solid #5dade2; transform: rotate(45deg); }
            .diamond.filled { background: #5dade2; }
            .cert-container { width: 85%; margin: 0 auto; box-shadow: 0 0 10px rgba(0,0,0,0.1); padding: 5px; background: white; }
            .cert-img { width: 100%; height: auto; }

            /* Exhibition */
            .exhib-page { padding: 40px 50px; background: #fff; }
            .exhib-title-box { margin-bottom: 20px; }
            .exhib-title { font-size: 30px; color: #2e86c1; font-weight: bold; text-transform: uppercase; }
            .exhib-line { width: 50px; height: 5px; background: #5dade2; margin-top: 5px; }

            .exhib-upper { display: flex; gap: 30px; height: 520px; margin-bottom: 20px; }
            .exhib-text-col { flex: 1.2; font-size: 14px; line-height: 1.7; color: #444; text-align: justify; }

            .exhib-img-stack { flex: 1; display: flex; flex-direction: column; gap: 15px; height: 100%; }
            .exhib-img-stack .img-wrapper { flex: 1; background: #f5faff; border-radius: 4px; overflow: hidden; border: 1px solid #e1f0ff; }
            .exhib-img-stack img { width: 100%; height: 100%; object-fit: contain; }

            .exhib-lower { display: flex; gap: 15px; height: 250px; }
            .exhib-lower .img-wrapper { flex: 1; background: #f5faff; border-radius: 4px; overflow: hidden; border: 1px solid #e1f0ff; }
            .exhib-lower img { width: 100%; height: 100%; object-fit: contain; }

            /* Back Cover */
            .back { background-color: #5dade2; color: white; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; }
            .qr-box { background: white; padding: 10px; border-radius: 8px; margin-bottom: 20px; }

            @page { @bottom-right { content: "Page " counter(page); color: #888; font-size: 10px; margin-right: 20px; margin-bottom: 10px; } }
        </style>
    </head>
    <body>

        <!-- Cover (Mock Data) -->
        <div class="full-page cover">
            {% if img.cover_bg %}<img src="{{ img.cover_bg }}" class="cover-bg">{% endif %}
            <div class="cover-overlay"></div>
            <div class="cover-content">
                {% if img.logo %}<img src="{{ img.logo }}" class="cover-logo">{% endif %}
                <div class="cover-year">{{ year }}</div>
                <h1>TechCorp Global<br>Solutions Ltd.</h1>
                <div class="cover-line"></div>
                <div class="cover-sub">Global Electronic Technology Catalog</div>
            </div>
        </div>

        <!-- Profile (Mock Data) -->
        <div class="full-page profile">
            <div class="page-title">Company Profile</div>
            <p><span class="highlight">TechCorp Global Solutions Ltd.</span> specializes in supplying <b>smart hi-tech products and solutions</b>, offering smart life monitoring, portable smart devices, security cameras, smart mobility solutions, and other related products.</p>
            <div class="profile-gallery">
                {% if img.profile_1 %}<img src="{{ img.profile_1 }}">{% else %}<div style="width:48%; background:#eee;"></div>{% endif %}
                {% if img.profile_2 %}<img src="{{ img.profile_2 }}">{% else %}<div style="width:48%; background:#eee;"></div>{% endif %}
            </div>
            <p>Established with a vision for future technologies, the company has emphasized serving the <b>global consumer experience</b>. We provide professional <span class="highlight">one-stop procurement solutions</span> with comprehensive warranty for all products.</p>
            <p>By integrating high-quality global suppliers, we are committed to delivering <b>value-for-money smart products</b>, ensuring quality, safety, and reliability in every item we supply.</p>
        </div>

        <!-- Catalog -->
        {% for cat_name, items in products.items() %}
        <div class="catalog-page">
            <div class="cat-header">{{ cat_name }}</div>
            <div class="grid">
                {% for item in items %}
                <div class="card">
                    <div class="card-img-box">
                        <!-- 使用 .get 方法安全提取 -->
                        {% if get_product_img(item.get('Image_Path', '')) %}
                            <img src="{{ get_product_img(item.get('Image_Path', '')) }}" class="card-img">
                        {% else %}
                            <span style="color:#ccc;">No Image</span>
                        {% endif %}
                    </div>
                    <div class="card-body">
                        {% if item.get('SubTitle') %}<div class="p-sub">{{ item.SubTitle }}</div>{% endif %}
                        <div class="p-name">{{ item.get('Product Name', 'Unknown') }}</div>
                        {% if item.get('Description') %}<div class="p-desc">{{ item.Description }}</div>{% endif %}
                    </div>
                </div>
                {% endfor %}
            </div>
        </div>
        {% endfor %}

        <!-- Certificate -->
        <div class="full-page cert-page">
            <div class="cert-title">CERTIFICATE</div>
            <div style="font-size:16px; color:#888;">Quality Safety Reliability</div>
            <div class="diamonds">
                <div class="diamond"></div><div class="diamond"></div>
                <div class="diamond filled"></div>
                <div class="diamond"></div><div class="diamond"></div>
            </div>
            <div class="cert-container">
                {% if img.certificate %}<img src="{{ img.certificate }}" class="cert-img">{% else %}<div style="height:300px; background:#f9f9f9; line-height:300px;">Certificate Image Placeholder</div>{% endif %}
            </div>
        </div>

        <!-- Exhibition (Mock Data) -->
        <div class="full-page exhib-page">
            <div class="exhib-title-box">
                <div class="exhib-title">Our Exhibition</div>
                <div class="exhib-line"></div>
            </div>

            <div class="exhib-upper">
                <div class="exhib-text-col">
                    The 2025 Global Smart Tech & Industry Expo was held successfully at the International Expo Center. With an exhibition area of 50,000 square meters, it attracted over 500 exhibitors from 16 countries and regions worldwide. All our strategic partners participated in this expo, showcasing our company's series of products in an all-around way. The exhibition items focus on smart living, assistive devices, health management and other tech fields, which highly coincide with our company's business scope, fully reflecting our commitment to industrial innovation.
                </div>
                <div class="exhib-img-stack">
                    <div class="img-wrapper">{% if img.ex1 %}<img src="{{ img.ex1 }}">{% endif %}</div>
                    <div class="img-wrapper">{% if img.ex2 %}<img src="{{ img.ex2 }}">{% endif %}</div>
                </div>
            </div>

            <div class="exhib-lower">
                <div class="img-wrapper">{% if img.ex3 %}<img src="{{ img.ex3 }}">{% endif %}</div>
                <div class="img-wrapper">{% if img.ex4 %}<img src="{{ img.ex4 }}">{% endif %}</div>
            </div>
        </div>

        <!-- Back Cover (Mock Data) -->
        <div class="full-page back">
            {% if img.qrcode %}
            <div class="qr-box"><img src="{{ img.qrcode }}" style="width:130px; height:130px;"></div>
            {% endif %}
            <p style="font-size:22px; font-weight:bold; margin-bottom:10px;">TechCorp Global Solutions Ltd.</p>
            <p style="font-size:14px; opacity:0.9; line-height:1.8;">
                Add: 123 Innovation Drive, Silicon Valley, CA<br>
                Web: www.techcorp-demo.com<br>
                Tel: +1 (555) 123-4567
            </p>
        </div>

    </body>
    </html>
    """

    print("3. Generating PDF...")

    def get_product_img_base64(path):
        if not path: return ""

        path_str = str(path).strip()

        # 【核心修正】：自动尝试加上 .png 或 .jpg 后缀
        filenames_to_try = [path_str]
        if not path_str.lower().endswith(('.png', '.jpg', '.jpeg')):
            filenames_to_try.append(f"{path_str}.png")
            filenames_to_try.append(f"{path_str}.jpg")

        for fname in filenames_to_try:
            candidates = [
                os.path.join(base_dir, 'assets', 'product_images', os.path.basename(fname)),
                os.path.join(base_dir, 'assets', fname),
                os.path.join(base_dir, fname)
            ]
            for p in candidates:
                if os.path.exists(p):
                    try:
                        ext = os.path.splitext(p)[1].lower()
                        mime = "image/png" if ext == ".png" else "image/jpeg"
                        with open(p, "rb") as f:
                            return f"data:{mime};base64,{base64.b64encode(f.read()).decode('utf-8')}"
                    except:
                        pass
        return ""

    # 使用基础 Environment 避免相对路径找不到模板的问题
    template = Environment(loader=FileSystemLoader(base_dir)).from_string(html_template_string)

    html_out = template.render(
        products=products_by_category,
        year=datetime.date.today().year,
        img=img_data,
        get_product_img=get_product_img_base64
    )

    try:
        HTML(string=html_out, base_url=base_dir).write_pdf(OUTPUT_PDF)
        print("=" * 40)
        print(f"✅ Success! PDF Generated: {OUTPUT_PDF}")
        print("=" * 40)
    except Exception as e:
        print(f"❌ Failed to generate PDF: {e}")


if __name__ == "__main__":
    generate_catalog()