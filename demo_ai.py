"""
Quick Demo - Sử dụng model multilingual nhỏ hơn để test nhanh
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from intent_accuracy_checker_ai import IntentAccuracyCheckerAI

def main():
    print("\n" + "=" * 80)
    print("🚀 DEMO NHANH - AI VERSION")
    print("=" * 80 + "\n")
    
    print("Đang sử dụng model multilingual (nhỏ hơn, nhanh hơn)...")
    
    # Sử dụng model multilingual (nhỏ, nhanh)
    checker = IntentAccuracyCheckerAI(
        "data.xlsx",
        model_name='sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'
    )
    
    # Test với 10 câu hỏi đại diện
    test_questions = [
        {
            'question': 'Làm thế nào để chuyển tiền cho người dùng cùng ngân hàng mình?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn chuyển tiền trong ngân hàng'
        },
        {
            'question': 'Cách chuyển khoản Napas trên ứng dụng này như thế nào?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Chuyển tiền Napas'
        },
        {
            'question': 'Làm sao để thanh toán hóa đơn tiền điện?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Thanh toán hóa đơn điện'
        },
        {
            'question': 'Cách thanh toán hóa đơn tiền nước trên app?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Thanh toán hóa đơn nước'
        },
        {
            'question': 'Tại sao tôi chuyển khoản bị báo lỗi?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn lỗi giao dịch'
        },
        {
            'question': 'Hướng dẫn đăng ký khoản vay thế chấp',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Đăng ký vay thế chấp'
        },
        {
            'question': 'Xin chào!',
            'expected_intent': 'Chào hỏi | Câu chào hỏi'
        },
        {
            'question': 'Cảm ơn bạn đã hỗ trợ!',
            'expected_intent': 'Chào hỏi | Câu cảm ơn'
        },
        {
            'question': 'App rất tuyệt vời!',
            'expected_intent': 'Chào hỏi | Câu khen'
        },
        {
            'question': 'Cho tôi biết chính sách vay tiêu dùng',
            'expected_intent': 'DOCUMENTS | Chính sách vay'
        }
    ]
    
    print(f"\n📝 Test với {len(test_questions)} câu hỏi mẫu\n")
    
    # Đánh giá
    results = checker.evaluate_test_set(test_questions, detailed_output=True)
    
    # Lưu kết quả
    checker.save_results(results, 'demo_ai_results.json')
    
    print("\n" + "=" * 80)
    print("TỔNG KẾT DEMO")
    print("=" * 80)
    print(f"🎯 Độ chính xác: {results['accuracy']:.2f}%")
    print(f"✅ Số câu đúng: {results['correct']}/{results['total']}")
    print(f"📊 Model: {results['model_used']}")
    print("=" * 80 + "\n")
    
    print("💡 Để test đầy đủ với model Vietnamese SBERT:")
    print("   python run_test_ai.py")
    print()

if __name__ == "__main__":
    main()
