import pandas as pd
import json
from openai import OpenAI
from sklearn.metrics import classification_report, accuracy_score

# ================= CẤU HÌNH =================

INPUT_FILE = "Template_Test_Bo_Cau_Hoi.xlsx" # File bạn đã điền câu hỏi
MODEL_NAME = "gpt-4o-mini" # Hoặc "gpt-4o" nếu muốn chính xác tuyệt đối

client = OpenAI(api_key=API_KEY)

# 1. Đọc dữ liệu Intent và Câu hỏi Test
print("⏳ Đang đọc dữ liệu...")
xls = pd.ExcelFile(INPUT_FILE)
df_test = pd.read_excel(xls, 'NHAP_CAU_HOI_TEST_TAI_DAY')
df_intents = pd.read_excel(xls, 'DANH_SACH_INTENT')

# Lọc bỏ những dòng chưa nhập câu hỏi test
df_test = df_test[df_test['USER_INPUT_TEST_QUESTION'].notna() & (df_test['USER_INPUT_TEST_QUESTION'] != '')]
print(f"✅ Tìm thấy {len(df_test)} câu hỏi test hợp lệ.")

# Tạo danh sách intent để gửi cho AI (Dạng JSON rút gọn để tiết kiệm token)
intent_list_str = df_intents[['doc_id', 'document']].to_json(orient='records', force_ascii=False)

# Hàm gọi AI để phân loại
def predict_intent(user_query):
    prompt = f"""
    Bạn là một trợ lý AI phân loại ý định (Intent Classification).
    Dưới đây là danh sách các Intent (ID và Tên):
    {intent_list_str}

    Nhiệm vụ: Hãy xác định Intent ID phù hợp nhất cho câu hỏi sau: "{user_query}"
    Chỉ trả về đúng 1 con số là ID của intent. Ví dụ: 14
    Nếu không chắc chắn, hãy chọn intent có ý nghĩa gần nhất.
    """
    
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": "Bạn là chuyên gia phân loại dữ liệu chính xác."},
                {"role": "user", "content": prompt}
            ],
            temperature=0  # Để kết quả nhất quán
        )
        return int(response.choices[0].message.content.strip())
    except Exception as e:
        print(f"Lỗi API: {e}")
        return -1

# 2. Chạy Test
print("🚀 Đang chạy test (Việc này có thể mất vài phút)...")
y_true = []
y_pred = []
bad_cases = []

for index, row in df_test.iterrows():
    query = row['USER_INPUT_TEST_QUESTION']
    expected_id = row['Expected_Intent_ID']
    
    # AI Dự đoán
    predicted_id = predict_intent(query)
    
    y_true.append(expected_id)
    y_pred.append(predicted_id)
    
    # Kiểm tra đúng sai để log lại
    if predicted_id != expected_id:
        print(f"❌ SAI: '{query}' -> AI đoán: {predicted_id} | Đúng là: {expected_id}")
        bad_cases.append({
            "Câu hỏi": query,
            "ID Đúng": expected_id,
            "Tên Intent Đúng": row['Expected_Intent_Name'],
            "ID AI Đoán": predicted_id
        })
    else:
        print(f"✅ ĐÚNG: '{query}'")

# 3. Báo cáo kết quả
accuracy = accuracy_score(y_true, y_pred)
print("\n" + "="*40)
print(f"KẾT QUẢ TỔNG QUAN")
print("="*40)
print(f"Độ chính xác (Accuracy): {accuracy:.2%}")
print(f"Tổng số câu hỏi: {len(df_test)}")
print(f"Số câu trả lời đúng: {len(df_test) - len(bad_cases)}")
print(f"Số câu trả lời sai: {len(bad_cases)}")

# Xuất file báo cáo các câu sai (nếu có)
if bad_cases:
    pd.DataFrame(bad_cases).to_excel("Ket_Qua_Test_Sai.xlsx", index=False)
    print("\n⚠️ Đã xuất danh sách các câu sai ra file 'Ket_Qua_Test_Sai.xlsx' để bạn kiểm tra lại.")