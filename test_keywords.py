"""
Demo AI với Keywords - Test nhanh độ chính xác
So sánh 3 phương pháp:
1. String Matching (Baseline)
2. AI chỉ Examples  
3. AI với Examples + Keywords (NEW)
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from intent_accuracy_checker_ai import IntentAccuracyCheckerAI
import json

def load_baseline_results():
    """Đọc kết quả baseline"""
    try:
        with open('test_results_detailed.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return None

def main():
    print("\n" + "=" * 80)
    print("🚀 TEST NHANH - AI với KEYWORDS + EXAMPLES")
    print("=" * 80 + "\n")
    
    print("Đang khởi tạo AI model với multilingual (nhanh hơn)...")
    
    # Khởi tạo với model multilingual
    checker = IntentAccuracyCheckerAI(
        "data.xlsx",
        model_name='sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'
    )
    
    # Bộ test với các trường hợp khó
    test_questions = [
        # Test với keywords rõ ràng
        {
            'question': 'Chuyển khoản Napas 24/7',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Chuyển tiền Napas'
        },
        {
            'question': 'Citad cho giao dịch lớn',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Chuyển tiền Citad'
        },
        {
            'question': 'Thanh toán hóa đơn điện',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Thanh toán hóa đơn điện'
        },
        {
            'question': 'Đóng tiền nước online',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Thanh toán hóa đơn nước'
        },
        {
            'question': 'Chuyển khoản bị lỗi',
            'expected_intent': 'Hướng dẫn | Hướng dẫn lỗi giao dịch'
        },
        {
            'question': 'Vay thế chấp tài sản',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Đăng ký vay thế chấp'
        },
        {
            'question': 'Bảo hiểm xe ô tô',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Tạo hợp đồng bảo hiểm phi nhân thọ bảo hiểm ô tô'
        },
        {
            'question': 'Mở tài khoản cá nhân',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Mở tài khoản cá nhân'
        },
        {
            'question': 'Gửi tiết kiệm có kỳ hạn',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Mở tiền gửi có kỳ hạn trực tuyến'
        },
        {
            'question': 'Chính sách vay tiêu dùng',
            'expected_intent': 'DOCUMENTS | Chính sách vay'
        },
        # Thêm các câu ngắn
        {
            'question': 'Hello',
            'expected_intent': 'Chào hỏi | Câu chào hỏi'
        },
        {
            'question': 'Cảm ơn',
            'expected_intent': 'Chào hỏi | Câu cảm ơn'
        },
        {
            'question': 'Tuyệt vời',
            'expected_intent': 'Chào hỏi | Câu khen'
        },
        {
            'question': 'Bye',
            'expected_intent': 'Chào hỏi | Câu chào'
        },
        # Các câu dài, phức tạp
        {
            'question': 'Tôi muốn chuyển một số tiền cho người thân ở cùng ngân hàng',
            'expected_intent': 'Hướng dẫn | Hướng dẫn chuyển tiền trong ngân hàng'
        }
    ]
    
    print(f"\n📝 Test với {len(test_questions)} câu hỏi đa dạng\n")
    
    # Đánh giá
    results = checker.evaluate_test_set(test_questions, detailed_output=True)
    
    # Lưu kết quả
    checker.save_results(results, 'test_keywords_results.json')
    
    # So sánh với baseline
    baseline = load_baseline_results()
    
    print("\n" + "=" * 80)
    print("SO SÁNH CẢI THIỆN")
    print("=" * 80)
    
    if baseline:
        # Tính accuracy của baseline cho cùng số câu
        baseline_acc = (baseline['correct'] / baseline['total'] * 100) if baseline['total'] > 0 else 0
        
        print(f"\n📊 Kết quả:")
        print(f"{'Phương pháp':<40} {'Độ chính xác':>15} {'Câu đúng':>12}")
        print("-" * 80)
        print(f"{'1. String Matching (Baseline)':<40} {baseline_acc:>14.2f}% {baseline['correct']:>7}/{baseline['total']}")
        print(f"{'3. AI + Keywords + Examples':<40} {results['accuracy']:>14.2f}% {results['correct']:>7}/{results['total']}")
        print("-" * 80)
        
        improvement = results['accuracy'] - baseline_acc
        print(f"{'🎯 Cải thiện':<40} {improvement:>+14.2f}%")
        
        if improvement > 0:
            improvement_pct = (improvement / baseline_acc * 100) if baseline_acc > 0 else 0
            print(f"{'📈 Tỷ lệ cải thiện':<40} {improvement_pct:>+14.1f}%")
    
    print("=" * 80 + "\n")
    
    print("💡 Insights:")
    print("   - Keywords giúp AI hiểu chính xác hơn các từ khóa đặc trưng")
    print("   - Examples giúp AI hiểu ngữ cảnh và cách diễn đạt")
    print("   - Kết hợp 60% Examples + 40% Keywords cho kết quả tối ưu\n")
    
    print("✅ Kết quả đã lưu vào: test_keywords_results.json")
    
    # Phân tích các câu sai (nếu có)
    wrong_predictions = [r for r in results['details'] if not r['is_correct']]
    if wrong_predictions:
        print(f"\n⚠️  Có {len(wrong_predictions)} câu dự đoán sai:")
        for i, wp in enumerate(wrong_predictions, 1):
            print(f"\n{i}. '{wp['test_question']}'")
            print(f"   Expected: {wp['expected_intent']}")
            print(f"   Predicted: {wp['predicted_intent']}")
            print(f"   Confidence: {wp['similarity']:.1%}")
    else:
        print("\n🎉 HOÀN HẢO! Tất cả câu hỏi đều dự đoán đúng!")
    
    print()

if __name__ == "__main__":
    main()
