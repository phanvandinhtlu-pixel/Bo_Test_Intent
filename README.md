# Chương Trình Đánh Giá Độ Chính Xác Phân Loại Intent

## Mô tả
Chương trình này đọc file Excel chứa dữ liệu về các intent và câu hỏi mẫu, sau đó so sánh bộ câu hỏi test với dữ liệu để đánh giá độ chính xác phân loại intent.

## Cấu trúc dữ liệu trong `data.xlsx`
- **doc_id**: ID của document
- **document**: Tên intent (ví dụ: "Hướng dẫn | Hướng dẫn chuyển tiền Napas")
- **description**: Mô tả về intent
- **examples**: Các câu hỏi mẫu tương ứng với intent
- **keyword**: Từ khóa liên quan
- **metadata**: Dữ liệu meta

## Các file trong dự án

### 1. `intent_accuracy_checker.py`
Class chính để thực hiện đánh giá độ chính xác:
- `IntentAccuracyChecker`: Class chính
  - `load_data()`: Đọc dữ liệu từ file Excel
  - `calculate_similarity()`: Tính độ tương đồng giữa 2 chuỗi
  - `find_best_intent_match()`: Tìm intent phù hợp nhất
  - `evaluate_test_set()`: Đánh giá tập câu hỏi test
  - `generate_sample_test_questions()`: Tạo câu hỏi test mẫu
  - `save_results()`: Lưu kết quả vào file JSON

### 2. `run_test.py`
Script chạy test với 34 câu hỏi được chuẩn bị sẵn, bao gồm:
- Chuyển tiền (trong ngân hàng, Napas, Citad, đến ngân hàng khác, đến số thẻ)
- Thanh toán hóa đơn (điện, nước)
- Lỗi giao dịch
- Vay vốn
- Bảo hiểm
- Mở tài khoản
- Tiết kiệm
- Chào hỏi, cảm ơn, khen, tạm biệt
- Chính sách

### 3. `demo.py`
Script demo đơn giản tạo 5 câu hỏi test mẫu ngẫu nhiên

### 4. `inspect_data.py`
Script để xem chi tiết cấu trúc file Excel

## Cách sử dụng

### Cách 1: Chạy demo nhanh
```bash
python demo.py
```
Kết quả sẽ được lưu vào `demo_results.json`

### Cách 2: Chạy bộ test đầy đủ
```bash
python run_test.py
```
Kết quả sẽ được lưu vào `test_results_detailed.json`

### Cách 3: Sử dụng câu hỏi tùy chỉnh
Tạo file Python mới:

```python
from intent_accuracy_checker import IntentAccuracyChecker

# Khởi tạo checker
checker = IntentAccuracyChecker("data.xlsx")

# Định nghĩa cột
question_column = 'examples'
intent_column = 'document'

# Tạo bộ câu hỏi test tùy chỉnh
custom_test_questions = [
    {
        'question': 'Làm sao để chuyển tiền cho bạn?',
        'expected_intent': 'Hướng dẫn | Hướng dẫn chuyển tiền trong ngân hàng'
    },
    {
        'question': 'Tôi muốn thanh toán hóa đơn điện',
        'expected_intent': 'Hướng dẫn | Hướng dẫn Thanh toán hóa đơn điện'
    },
    # Thêm câu hỏi khác...
]

# Đánh giá
results = checker.evaluate_test_set(
    custom_test_questions, 
    question_column, 
    intent_column
)

# Lưu kết quả
checker.save_results(results, 'my_results.json')

# In độ chính xác
print(f"Độ chính xác: {results['accuracy']:.2f}%")
```

## Kết quả đầu ra

### Console Output
Chương trình sẽ hiển thị:
1. Thông tin về file Excel và dữ liệu
2. Danh sách câu hỏi test
3. Kết quả từng câu hỏi:
   - ✓ hoặc ✗ 
   - Câu hỏi test
   - Intent mong đợi
   - Intent dự đoán
   - Độ tương đồng
   - Câu hỏi khớp nhất trong dữ liệu
   - Kết quả ĐÚNG/SAI
4. Tổng kết:
   - Tổng số câu hỏi
   - Số câu đúng/sai
   - Độ chính xác tổng thể

### File JSON
Kết quả được lưu dưới dạng JSON:
```json
{
  "accuracy": 85.5,
  "total": 34,
  "correct": 29,
  "incorrect": 5,
  "details": [
    {
      "test_question": "Làm sao để chuyển tiền?",
      "expected_intent": "Hướng dẫn | Hướng dẫn chuyển tiền",
      "predicted_intent": "Hướng dẫn | Hướng dẫn chuyển tiền", 
      "similarity": 0.85,
      "is_correct": true,
      "matched_question": "..."
    }
  ],
  "timestamp": "2026-01-06T14:43:06.769146"
}
```

## Lưu ý quan trọng

### 1. Độ chính xác thấp
Nếu độ chính xác là 0% hoặc rất thấp, có thể do:
- **Tên intent không khớp chính xác**: Kiểm tra xem tên intent trong `expected_intent` có giống hệt trong file Excel không  - Sử dụng `inspect_data.py` để xem danh sách intent chính xác
- **Dữ liệu ít**: File Excel cần có đủ ví dụ cho mỗi intent
- **Câu hỏi test khác biệt quá nhiều**: Câu hỏi test nên tương tự các ví dụ trong Excel

### 2. Thuật toán so sánh
Hiện tại sử dụng **SequenceMatcher** để tính độ tương đồng chuỗi (string matching đơn giản)

Để cải thiện:
- Sử dụng word embeddings (Word2Vec, BERT, PhoBERT)
- Sử dụng cosine similarity với TF-IDF
- Fine-tune model NLP cho tiếng Việt

### 3. Cải thiện độ chính xác
- **Thêm dữ liệu**: Bổ sung nhiều ví dụ câu hỏi cho mỗi intent trong Excel
- **Làm sạch dữ liệu**: Chuẩn hóa text, loại bỏ ký tự đặc biệt
- **Sử dụng model ML**: Train model phân loại text (Naive Bayes, SVM, Neural Networks)

## Ví dụ về kết quả

```
================================================================================
KẾT QUẢ ĐÁNH GIÁ
================================================================================

✓ Câu hỏi 1/34:
  Câu hỏi test: Làm thế nào để chuyển tiền cho người dùng cùng ngân hàng mình?
  Intent mong đợi: Hướng dẫn | Hướng dẫn chuyển tiền trong ngân hàng
  Intent dự đoán: Hướng dẫn | Hướng dẫn chuyển tiền trong ngân hàng
  Độ tương đồng: 10.27%
  Câu hỏi khớp: Làm thế nào để chuyển tiền cho người dùng cùng ngân hàng mình?...
  Kết quả: ĐÚNG

================================================================================
TỔNG KẾT
================================================================================
Tổng số câu hỏi: 34
Số câu đúng: 29
Số câu sai: 5
ĐỘ CHÍNH XÁC: 85.29%
================================================================================
```

## Yêu cầu hệ thống
- Python 3.7+
- pandas
- openpyxl

Cài đặt:
```bash
pip install pandas openpyxl
```

## Tác giả
- Tạo ngày: 2026-01-06
- Mục đích: Đánh giá độ chính xác phân loại intent cho chatbot/assistant AI
