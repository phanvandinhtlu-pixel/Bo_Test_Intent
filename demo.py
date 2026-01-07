"""
Demo script để kiểm tra Intent Accuracy Checker
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from intent_accuracy_checker import IntentAccuracyChecker

def main():
    # Khởi tạo checker
    checker = IntentAccuracyChecker("data.xlsx")
    
    # Lấy tên các cột
    columns = list(checker.intent_data.columns)
    print(f"\nDanh sách cột trong file Excel: {columns}\n")
    
    if len(columns) >= 2:
        # Giả sử cột đầu tiên là câu hỏi, cột thứ hai là intent
        question_column = columns[0]
        intent_column = columns[1]
        
        print(f"Sử dụng cột câu hỏi: '{question_column}'")
        print(f"Sử dụng cột intent: '{intent_column}'\n")
        
        # Tạo 5 câu hỏi test mẫu
        print("Đang tạo bộ câu hỏi test mẫu...\n")
        sample_questions = checker.generate_sample_test_questions(
            question_column, 
            intent_column, 
            num_samples=5
        )
        
        # Đánh giá
        results = checker.evaluate_test_set(
            sample_questions, 
            question_column, 
            intent_column
        )
        
        # Lưu kết quả
        checker.save_results(results, 'demo_results.json')
        
        print("\nHoàn thành! Kết quả đã được lưu vào demo_results.json")
    else:
        print("File Excel cần có ít nhất 2 cột!")

if __name__ == "__main__":
    main()
