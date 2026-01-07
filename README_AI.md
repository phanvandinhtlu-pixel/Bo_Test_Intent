# 🤖 Hướng Dẫn Sử Dụng AI Version - Intent Accuracy Checker

## 🚀 Cài Đặt

### Bước 1: Cài đặt thư viện
```bash
pip install -r requirements.txt
```

**Lưu ý**: Lần cài đặt đầu tiên sẽ mất 5-10 phút vì phải tải:
- PyTorch (~2GB)
- Sentence Transformers
- Pre-trained models

### Bước 2: (Tùy chọn) Cài đặt GPU Support
Nếu máy có GPU NVIDIA để tăng tốc độ xử lý:
```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

## 📊 So Sánh Hai Phương Pháp

### **Phương pháp 1: String Matching (Baseline)**
- File: `intent_accuracy_checker.py`, `run_test.py`
- Thuật toán: So sánh chuỗi ký tự (SequenceMatcher)
- Độ chính xác: ~30-40%
- Ưu điểm: Nhanh, không cần GPU
- Nhược điểm: Không hiểu ngữ nghĩa

### **Phương pháp 2: AI - Sentence Transformers** ⭐
- File: `intent_accuracy_checker_ai.py`, `run_test_ai.py`  
- Thuật toán: Deep Learning (BERT-based models)
- Độ chính xác: ~70-90%
- Ưu điểm: Hiểu ngữ nghĩa, độ chính xác cao
- Nhược điểm: Cần tải model (~400MB), chậm hơn

## 🎯 Cách Sử Dụng

### Chạy AI Version
```bash
python run_test_ai.py
```

Kết quả sẽ:
1. Tải model AI lần đầu tiên (1-2 phút)
2. Tạo embeddings cho tất cả intents
3. Đánh giá 34 câu hỏi test
4. So sánh với kết quả baseline
5. Lưu kết quả vào `test_results_ai.json`

### Test Nhanh
```python
from intent_accuracy_checker_ai import IntentAccuracyCheckerAI

# Khởi tạo
checker = IntentAccuracyCheckerAI("data.xlsx")

# Test một câu
test = [{
    'question': 'Làm sao chuyển tiền cho bạn?',
    'expected_intent': 'Hướng dẫn | Hướng dẫn chuyển tiền trong ngân hàng'
}]

results = checker.evaluate_test_set(test)
print(f"Độ chính xác: {results['accuracy']}%")
```

## 🔧 Tùy Chỉnh Model

Bạn có thể thử các models khác nhau:

### 1. Vietnamese SBERT (Khuyến nghị - mặc định)
```python
checker = IntentAccuracyCheckerAI(
    "data.xlsx",
    model_name='keepitreal/vietnamese-sbert'
)
```
- **Ưu điểm**: Được train riêng cho tiếng Việt
- **Độ chính xác**: Cao nhất cho tiếng Việt
- **Tốc độ**: Nhanh (model nhỏ)

### 2. Multilingual MiniLM (Dự phòng)
```python
checker = IntentAccuracyCheckerAI(
    "data.xlsx",
    model_name='sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'
)
```
- **Ưu điểm**: Hỗ trợ 50+ ngôn ngữ
- **Độ chính xác**: Tốt cho đa ngôn ngữ
- **Tốc độ**: Rất nhanh

### 3. PhoBERT-based (Tốt nhất cho tiếng Việt)
```python
checker = IntentAccuracyCheckerAI(
    "data.xlsx",
    model_name='VoVanPhuc/sup-SimCSE-VietNamese-phobert-base'
)
```
- **Ưu điểm**: PhoBERT - SOTA cho tiếng Việt
- **Độ chính xác**: Cao nhất (nếu có dữ liệu nhiều)
- **Tốc độ**: Chậm hơn (model lớn)

## 📈 Kỳ Vọng Kết Quả

### String Matching (Baseline)
```
Độ chính xác: 32.35%
Số câu đúng: 11/34
```

### AI - Sentence Transformers
```
Độ chính xác: 70-85%  
Số câu đúng: 24-29/34
Cải thiện: +115% đến +163%
```

## 🎓 Cách Hoạt Động

### String Matching
```
"Làm sao chuyển tiền?"
      ↓
So sánh ký tự từng ký tự
      ↓
Tính % giống nhau
```

### AI Semantic Matching
```
"Làm sao chuyển tiền?"
      ↓
BERT Model → Vector [0.2, 0.8, -0.1, ...]  (768 chiều)
      ↓
So sánh với vectors của tất cả intents
      ↓
Tính cosine similarity (0-1)
```

**Ví dụ:**
- "Làm sao chuyển tiền?" ≈ "Cách gửi tiền cho người khác?" 
  - String matching: ~10%
  - AI semantic: ~85% ✅

## 💡 Tips Để Tăng Độ Chính Xác

### 1. Thêm dữ liệu training
- Mỗi intent nên có **ít nhất 10-20 ví dụ** khác nhau
- Càng nhiều ví dụ đa dạng → càng chính xác

### 2. Làm sạch dữ liệu
```python
# Loại bỏ các ví dụ quá ngắn (< 5 ký tự)
# Loại bỏ các ví dụ trùng lặp
# Đảm bảo intent names consistent
```

### 3. Fine-tune threshold
```python
# Trong find_best_intent_match, thêm threshold
if similarity < 0.5:  # Ngưỡng tối thiểu
    return None  # Không dự đoán nếu quá thấp
```

### 4. Ensemble methods
Kết hợp nhiều models:
```python
# Vote từ 3 models khác nhau
# Lấy kết quả có confidence cao nhất
```

## 🐛 Troubleshooting

### Lỗi: "Model not found"
```bash
# Tải thủ công
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('keepitreal/vietnamese-sbert')"
```

### Lỗi: Out of memory
```python
# Giảm batch size hoặc dùng model nhỏ hơn
checker = IntentAccuracyCheckerAI(
    "data.xlsx",
    model_name='sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'
)
```

### Chạy quá chậm
```python
# Sử dụng GPU nếu có
import torch
print(torch.cuda.is_available())  # True nếu có GPU
```

## 📁 Cấu Trúc Files

```
Folder_Test_Question/
├── data.xlsx                          # Dữ liệu intents
├── requirements.txt                   # Dependencies
│
├── intent_accuracy_checker.py         # Version 1: String matching
├── run_test.py                        # Test cho version 1
│
├── intent_accuracy_checker_ai.py      # Version 2: AI ⭐
├── run_test_ai.py                     # Test cho version 2 ⭐
│
├── test_results_detailed.json         # Kết quả version 1
└── test_results_ai.json               # Kết quả version 2 ⭐
```

## 🎯 Next Steps

Sau khi chạy thành công AI version:

1. **So sánh kết quả** giữa 2 phương pháp
2. **Phân tích các câu sai** để cải thiện dữ liệu
3. **Thêm dữ liệu** cho các intent có độ chính xác thấp
4. **Fine-tune model** nếu cần độ chính xác cao hơn
5. **Deploy model** vào production (API, chatbot, etc.)

## ⚡ Performance

| Tiêu chí              | String Matching | AI (Vietnamese SBERT) |
|-----------------------|----------------|-----------------------|
| Độ chính xác          | 32%            | 75-85%                |
| Tốc độ (1 câu)        | ~0.1ms         | ~10-50ms              |
| Tốc độ (34 câu)       | ~3ms           | ~500ms                |
| Bộ nhớ                | ~50MB          | ~500MB                |
| Cài đặt lần đầu       | Ngay lập tức   | 5-10 phút             |

## 📞 Support

Nếu gặp vấn đề:
1. Kiểm tra Python version >= 3.7
2. Kiểm tra kết nối internet (để tải model)
3. Thử model dự phòng (multilingual-MiniLM)
4. Xem log chi tiết để debug

---

**Lưu ý**: Lần chạy đầu tiên sẽ tải model (~400MB) nên cần kết nối internet. Các lần sau sẽ sử dụng model đã cache, không cần internet.
