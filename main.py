import requests
import os
from fpdf import FPDF
from tqdm import tqdm

# CẤU HÌNH Ở ĐÂY
ARK_ID = "bpt6k3324700h"  # ID của cuốn sách
TOTAL_PAGES = 516          # Tổng số trang bạn muốn tải
OUTPUT_NAME = "Tai_lieu_Gallica.pdf"

def download_gallica():
    pdf = FPDF()
    print(f"Đang bắt đầu tải {TOTAL_PAGES} trang...")

    for i in tqdm(range(1, TOTAL_PAGES + 1)):
        # Link trực tiếp lấy ảnh chất lượng cao từ Gallica
        img_url = f"https://gallica.bnf.fr/iiif/ark:/12148/{ARK_ID}/f{i}/full/pct:100/0/native.jpg"
        
        try:
            response = requests.get(img_url, timeout=20)
            if response.status_code == 200:
                img_path = f"page_{i}.jpg"
                with open(img_path, 'wb') as f:
                    f.write(response.content)
                
                # Thêm vào PDF
                pdf.add_page()
                # Tự động căn chỉnh ảnh vào trang PDF
                pdf.image(img_path, 0, 0, 210, 297) # Cỡ A4
                os.remove(img_path) # Tải xong trang nào xóa ảnh đó cho sạch máy
            else:
                print(f"\nLỗi trang {i}: Status {response.status_code}")
        except Exception as e:
            print(f"\nLỗi kết nối trang {i}: {e}")

    pdf.output(OUTPUT_NAME, "F")
    print(f"\nXONG! File của bạn là: {OUTPUT_NAME}")

if __name__ == "__main__":
    download_gallica()