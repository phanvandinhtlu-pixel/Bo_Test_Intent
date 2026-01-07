"""
Script để xem cấu trúc chi tiết của file data.xlsx
"""
import pandas as pd
import sys
sys.stdout.reconfigure(encoding='utf-8')

# Đọc file Excel
df = pd.read_excel('data.xlsx')

print("=" * 80)
print("THÔNG TIN CHI TIẾT VỀ DỮ LIỆU")
print("=" * 80)
print(f"\nSố hàng: {len(df)}")
print(f"Số cột: {len(df.columns)}")
print(f"\nCác cột: {list(df.columns)}")

print("\n" + "=" * 80)
print("MẪU DỮ LIỆU (10 hàng đầu tiên)")
print("=" * 80)

# Hiển thị từng hàng một cách rõ ràng
for idx in range(min(10, len(df))):
    print(f"\n--- Hàng {idx} ---")
    for col in df.columns:
        value = df.iloc[idx][col]
        # Chỉ hiển thị 100 ký tự đầu tiên nếu giá trị quá dài
        if isinstance(value, str) and len(value) > 100:
            value = value[:100] + "..."
        print(f"{col}: {value}")

print("\n" + "=" * 80)
print("CÁC INTENT TRONG DỮ LIỆU")
print("=" * 80)

# Giả sử cột 'document' là intent
if 'document' in df.columns:
    unique_intents = df['document'].unique()
    print(f"\nSố lượng intent: {len(unique_intents)}")
    print("\nDanh sách các intent:")
    for i, intent in enumerate(unique_intents, 1):
        if isinstance(intent, str) and len(intent) > 80:
            intent_display = intent[:80] + "..."
        else:
            intent_display = intent
        print(f"{i}. {intent_display}")

# Kiểm tra cột examples
if 'examples' in df.columns:
    print("\n" + "=" * 80)
    print("MẪU CÂU HỎI TRONG CỘT 'examples'")
    print("=" * 80)
    
    for idx in range(min(5, len(df))):
        intent = df.iloc[idx]['document']
        examples = df.iloc[idx]['examples']
        
        print(f"\n--- Intent: {intent} ---")
        print(f"Examples: {examples}")
