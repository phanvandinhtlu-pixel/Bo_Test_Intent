import pandas as pd
import numpy as np
from difflib import SequenceMatcher
import json
from datetime import datetime
import unicodedata

class IntentAccuracyChecker:
    def __init__(self, excel_file_path):
        """
        Khởi tạo Intent Accuracy Checker
        
        Args:
            excel_file_path: Đường dẫn đến file Excel chứa dữ liệu intent
        """
        self.excel_file = excel_file_path
        self.intent_data = None
        self.load_data()
    
    def load_data(self):
        """Đọc dữ liệu từ file Excel"""
        try:
            # Đọc tất cả các sheet trong Excel
            excel_file = pd.ExcelFile(self.excel_file)
            print(f"✓ Đã tải file: {self.excel_file}")
            print(f"✓ Các sheet có sẵn: {excel_file.sheet_names}\n")
            
            # Đọc sheet đầu tiên (hoặc bạn có thể chỉ định sheet cụ thể)
            self.intent_data = pd.read_excel(self.excel_file, sheet_name=0)
            
            print("=" * 60)
            print("CẤU TRÚC DỮ LIỆU")
            print("=" * 60)
            print(f"Số hàng: {len(self.intent_data)}")
            print(f"Các cột: {list(self.intent_data.columns)}")
            print("\nMẫu dữ liệu (5 hàng đầu):")
            print(self.intent_data.head())
            print("=" * 60 + "\n")
            
        except Exception as e:
            print(f"❌ Lỗi khi đọc file Excel: {e}")
            raise
    
    def calculate_similarity(self, str1, str2):
        """
        Tính độ tương đồng giữa 2 chuỗi
        
        Args:
            str1: Chuỗi thứ nhất
            str2: Chuỗi thứ hai
            
        Returns:
            float: Độ tương đồng (0-1)
        """
        if pd.isna(str1) or pd.isna(str2):
            return 0.0
        
        # Chuẩn hóa Unicode để đảm bảo dấu được mã hóa nhất quán
        str1 = unicodedata.normalize('NFC', str(str1)).lower().strip()
        str2 = unicodedata.normalize('NFC', str(str2)).lower().strip()
        
        return SequenceMatcher(None, str1, str2).ratio()
    
    def find_best_intent_match(self, test_question, question_column, intent_column):
        """
        Tìm intent phù hợp nhất cho câu hỏi test
        
        Args:
            test_question: Câu hỏi cần kiểm tra
            question_column: Tên cột chứa câu hỏi mẫu
            intent_column: Tên cột chứa intent
            
        Returns:
            dict: Thông tin về kết quả khớp tốt nhất
        """
        best_match = {
            'predicted_intent': None,
            'similarity': 0.0,
            'matched_question': None
        }
        
        for idx, row in self.intent_data.iterrows():
            sample_question = row[question_column]
            intent = row[intent_column]
            
            similarity = self.calculate_similarity(test_question, sample_question)
            
            if similarity > best_match['similarity']:
                best_match['similarity'] = similarity
                best_match['predicted_intent'] = intent
                best_match['matched_question'] = sample_question
        
        return best_match
    
    def evaluate_test_set(self, test_questions, question_column, intent_column):
        """
        Đánh giá tập câu hỏi test
        
        Args:
            test_questions: List các dict chứa 'question' và 'expected_intent'
            question_column: Tên cột chứa câu hỏi mẫu trong Excel
            intent_column: Tên cột chứa intent trong Excel
            
        Returns:
            dict: Kết quả đánh giá
        """
        results = []
        correct = 0
        total = len(test_questions)
        
        print("\n" + "=" * 80)
        print("KẾT QUẢ ĐÁNH GIÁ")
        print("=" * 80)
        
        for i, test_item in enumerate(test_questions, 1):
            question = test_item['question']
            expected_intent = test_item['expected_intent']
            
            # Tìm intent phù hợp nhất
            match_result = self.find_best_intent_match(
                question, 
                question_column, 
                intent_column
            )
            
            predicted_intent = match_result['predicted_intent']
            similarity = match_result['similarity']
            
            # Chuẩn hóa Unicode trước khi so sánh
            expected_normalized = unicodedata.normalize('NFC', str(expected_intent)).strip()
            predicted_normalized = unicodedata.normalize('NFC', str(predicted_intent)).strip()
            
            # Kiểm tra xem dự đoán có đúng không
            is_correct = (expected_normalized == predicted_normalized)
            if is_correct:
                correct += 1
            
            # Lưu kết quả
            result = {
                'test_question': question,
                'expected_intent': expected_intent,
                'predicted_intent': predicted_intent,
                'similarity': similarity,
                'is_correct': is_correct,
                'matched_question': match_result['matched_question']
            }
            results.append(result)
            
            # In kết quả
            status = "✓" if is_correct else "✗"
            print(f"\n{status} Câu hỏi {i}/{total}:")
            print(f"  Câu hỏi test: {question}")
            print(f"  Intent mong đợi: {expected_intent}")
            print(f"  Intent dự đoán: {predicted_intent}")
            print(f"  Độ tương đồng: {similarity:.2%}")
            print(f"  Câu hỏi khớp: {match_result['matched_question']}")
            print(f"  Kết quả: {'ĐÚNG' if is_correct else 'SAI'}")
        
        # Tính toán độ chính xác
        accuracy = (correct / total * 100) if total > 0 else 0
        
        print("\n" + "=" * 80)
        print("TỔNG KẾT")
        print("=" * 80)
        print(f"Tổng số câu hỏi: {total}")
        print(f"Số câu đúng: {correct}")
        print(f"Số câu sai: {total - correct}")
        print(f"ĐỘ CHÍNH XÁC: {accuracy:.2f}%")
        print("=" * 80 + "\n")
        
        return {
            'accuracy': accuracy,
            'total': total,
            'correct': correct,
            'incorrect': total - correct,
            'details': results
        }
    
    def generate_sample_test_questions(self, question_column, intent_column, num_samples=5):
        """
        Tạo bộ câu hỏi test mẫu từ dữ liệu
        
        Args:
            question_column: Tên cột chứa câu hỏi
            intent_column: Tên cột chứa intent
            num_samples: Số lượng mẫu cần tạo
            
        Returns:
            list: Danh sách câu hỏi test mẫu
        """
        if len(self.intent_data) < num_samples:
            num_samples = len(self.intent_data)
        
        # Lấy mẫu ngẫu nhiên
        sample_data = self.intent_data.sample(n=num_samples)
        
        test_questions = []
        for _, row in sample_data.iterrows():
            test_questions.append({
                'question': row[question_column],
                'expected_intent': row[intent_column]
            })
        
        return test_questions
    
    def save_results(self, results, output_file='results.json'):
        """
        Lưu kết quả vào file JSON
        
        Args:
            results: Kết quả đánh giá
            output_file: Đường dẫn file output
        """
        try:
            # Thêm timestamp
            results['timestamp'] = datetime.now().isoformat()
            
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(results, f, ensure_ascii=False, indent=2)
            
            print(f"✓ Đã lưu kết quả vào: {output_file}")
        except Exception as e:
            print(f"❌ Lỗi khi lưu kết quả: {e}")


def main():
    """Hàm chính để chạy chương trình"""
    
    # Đường dẫn file Excel
    excel_file = "data.xlsx"
    
    print("\n" + "=" * 80)
    print("CHƯƠNG TRÌNH ĐÁNH GIÁ ĐỘ CHÍNH XÁC INTENT")
    print("=" * 80 + "\n")
    
    # Khởi tạo checker
    checker = IntentAccuracyChecker(excel_file)
    
    # Bạn cần điều chỉnh tên cột này theo file Excel thực tế của bạn
    # Ví dụ: 'question', 'intent', 'câu hỏi', 'ý định', etc.
    print("Vui lòng kiểm tra tên cột ở trên và điều chỉnh code nếu cần.\n")
    
    # Giả sử cột đầu tiên là câu hỏi, cột thứ hai là intent
    # Bạn cần thay đổi theo cấu trúc thực tế của file
    columns = list(checker.intent_data.columns)
    
    if len(columns) >= 2:
        question_column = columns[0]  # Thay đổi nếu cần
        intent_column = columns[1]     # Thay đổi nếu cần
        
        print(f"Sử dụng cột câu hỏi: '{question_column}'")
        print(f"Sử dụng cột intent: '{intent_column}'\n")
        
        # VÍ DỤ 1: Tạo bộ câu hỏi test mẫu
        print("=" * 80)
        print("CÁCH 1: SỬ DỤNG BỘ CÂU HỎI MẪU TỰ ĐỘNG")
        print("=" * 80)
        
        sample_questions = checker.generate_sample_test_questions(
            question_column, 
            intent_column, 
            num_samples=10
        )
        
        print(f"\nĐã tạo {len(sample_questions)} câu hỏi test mẫu:")
        for i, q in enumerate(sample_questions, 1):
            print(f"{i}. {q['question']} -> {q['expected_intent']}")
        
        # Đánh giá
        results = checker.evaluate_test_set(
            sample_questions, 
            question_column, 
            intent_column
        )
        
        # Lưu kết quả
        checker.save_results(results, 'sample_results.json')
        
        # VÍ DỤ 2: Sử dụng bộ câu hỏi tùy chỉnh
        print("\n" + "=" * 80)
        print("CÁCH 2: SỬ DỤNG BỘ CÂU HỎI TÙY CHỈNH")
        print("=" * 80)
        print("\nĐể sử dụng bộ câu hỏi tùy chỉnh, hãy tạo list như sau:\n")
        print("""
custom_test_questions = [
    {
        'question': 'Câu hỏi test của bạn 1',
        'expected_intent': 'Intent mong đợi'
    },
    {
        'question': 'Câu hỏi test của bạn 2',
        'expected_intent': 'Intent mong đợi'
    },
    # ... thêm các câu hỏi khác
]

results = checker.evaluate_test_set(
    custom_test_questions, 
    question_column, 
    intent_column
)
        """)
    else:
        print("❌ File Excel cần có ít nhất 2 cột (câu hỏi và intent)")


if __name__ == "__main__":
    main()
