"""
Script chạy test với AI - So sánh độ chính xác giữa AI và String Matching
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from intent_accuracy_checker_ai import IntentAccuracyCheckerAI
import json

def load_baseline_results():
    """Đọc kết quả baseline từ file"""
    try:
        with open('test_results_detailed.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return None

def main():
    print("\n" + "=" * 80)
    print("🤖 CHƯƠNG TRÌNH ĐÁNH GIÁ INTENT SỬ DỤNG AI")
    print("=" * 80 + "\n")
    
    # Khởi tạo AI checker
    checker = IntentAccuracyCheckerAI("data.xlsx")
    
    # Bộ câu hỏi test (giống run_test.py)
    test_questions = [
        # Chuyển tiền trong ngân hàng
        {
            'question': 'Làm thế nào để chuyển tiền cho người dùng cùng ngân hàng mình?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn chuyển tiền trong ngân hàng'
        },
        {
            'question': 'Cách chuyển khoản nội bộ trên app như thế nào?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn chuyển tiền trong ngân hàng'
        },
        
        # Chuyển tiền Napas
        {
            'question': 'Cách chuyển khoản Napas trên ứng dụng này như thế nào?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Chuyển tiền Napas'
        },
        {
            'question': 'Hướng dẫn mình các bước chuyển tiền nhanh 24/7',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Chuyển tiền Napas'
        },
        
        # Chuyển tiền Citad
        {
            'question': 'Cách thực hiện chuyển tiền qua hệ thống Citad như thế nào?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Chuyển tiền Citad'
        },
        {
            'question': 'Làm sao để chuyển tiền Citad cho các giao dịch giá trị lớn?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Chuyển tiền Citad'
        },
        
        # Chuyển tiền đến ngân hàng khác
        {
            'question': 'Làm thế nào để chuyển tiền từ app này sang ngân hàng khác?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Chuyển tiền đến Ngân hàng khác'
        },
        {
            'question': 'Cách chuyển khoản cho một người không dùng chung ngân hàng với mình',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Chuyển tiền đến Ngân hàng khác'
        },
        
        # Chuyển tiền đến số thẻ
        {
            'question': 'Cách chuyển khoản vào số thẻ ngân hàng như thế nào?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Chuyển tiền đến số thẻ'
        },
        {
            'question': 'Hướng dẫn mình gửi tiền bằng dãy số in trên mặt trước thẻ',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Chuyển tiền đến số thẻ'
        },
        
        # Thanh toán hóa đơn điện
        {
            'question': 'Làm sao để thanh toán hóa đơn tiền điện?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Thanh toán hóa đơn điện'
        },
        {
            'question': 'Hướng dẫn cách đóng tiền điện qua app',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Thanh toán hóa đơn điện'
        },
        
        # Thanh toán hóa đơn nước
        {
            'question': 'Cách thanh toán hóa đơn tiền nước trên app?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Thanh toán hóa đơn nước'
        },
        {
            'question': 'Hướng dẫn mình đóng tiền nước qua ứng dụng',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Thanh toán hóa đơn nước'
        },
        
        # Lỗi giao dịch
        {
            'question': 'Tại sao tôi chuyển khoản bị báo lỗi?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn lỗi giao dịch'
        },
        {
            'question': 'Giao dịch chuyển tiền không thành công thì phải làm sao?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn lỗi giao dịch'
        },
        
        # Đăng ký vay
        {
            'question': 'Hướng dẫn đăng ký khoản vay thế chấp',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Đăng ký vay thế chấp'
        },
        {
            'question': 'Làm thế nào để xin vay có tài sản thế chấp?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Đăng ký vay thế chấp'
        },
        
        # Bảo hiểm
        {
            'question': 'Cách tạo hợp đồng bảo hiểm ô tô',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Tạo hợp đồng bảo hiểm phi nhân thọ bảo hiểm ô tô'
        },
        {
            'question': 'Hướng dẫn làm hợp đồng bảo hiểm xe hơi',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Tạo hợp đồng bảo hiểm phi nhân thọ bảo hiểm ô tô'
        },
        
        # Mở tài khoản
        {
            'question': 'Làm thế nào để mở tài khoản cá nhân?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Mở tài khoản cá nhân'
        },
        {
            'question': 'Hướng dẫn tạo tài khoản mới cho cá nhân',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Mở tài khoản cá nhân'
        },
        
        # Tiết kiệm
        {
            'question': 'Cách mở sổ tiết kiệm trực tuyến',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Mở tiền gửi có kỳ hạn trực tuyến'
        },
        {
            'question': 'Hướng dẫn gửi tiết kiệm online',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Mở tiền gửi có kỳ hạn trực tuyến'
        },
        
        # Chào hỏi
        {
            'question': 'Xin chào!',
            'expected_intent': 'Chào hỏi | Câu chào hỏi'
        },
        {
            'question': 'Hello, tôi muốn hỏi về dịch vụ',
            'expected_intent': 'Chào hỏi | Câu chào hỏi'
        },
        
        # Cảm ơn
        {
            'question': 'Cảm ơn bạn đã hỗ trợ!',
            'expected_intent': 'Chào hỏi | Câu cảm ơn'
        },
        {
            'question': 'Thanks nhiều nhé',
            'expected_intent': 'Chào hỏi | Câu cảm ơn'
        },
        
        # Khen
        {
            'question': 'App rất tuyệt vời!',
            'expected_intent': 'Chào hỏi | Câu khen'
        },
        {
            'question': 'Dịch vụ quá tốt',
            'expected_intent': 'Chào hỏi | Câu khen'
        },
        
        # Tạm biệt
        {
            'question': 'Tạm biệt nhé!',
            'expected_intent': 'Chào hỏi | Câu chào'
        },
        {
            'question': 'Bye bye',
            'expected_intent': 'Chào hỏi | Câu chào'
        },
        
        # Chính sách
        {
            'question': 'Cho tôi biết chính sách vay tiêu dùng',
            'expected_intent': 'DOCUMENTS | Chính sách vay'
        },
        {
            'question': 'Xin hỏi về các điều khoản vay vốn',
            'expected_intent': 'DOCUMENTS | Chính sách vay'
        }
    ]
    
    print(f"📝 Số câu hỏi test: {len(test_questions)}\n")
    
    # Đánh giá với AI
    ai_results = checker.evaluate_test_set(test_questions, detailed_output=True)
    
    # Lưu kết quả
    checker.save_results(ai_results, 'test_results_ai.json')
    
    # So sánh với baseline nếu có
    baseline_results = load_baseline_results()
    if baseline_results:
        print("\n" + "=" * 80)
        print("SO SÁNH KẾT QUẢ")
        print("=" * 80)
        print(f"\n{'Phương pháp':<35} {'Độ chính xác':>15} {'Câu đúng':>12}")
        print("-" * 80)
        print(f"{'String Matching (Baseline)':<35} {baseline_results['accuracy']:>14.2f}% {baseline_results['correct']:>7}/{baseline_results['total']}")
        print(f"{'AI - Sentence Transformers':<35} {ai_results['accuracy']:>14.2f}% {ai_results['correct']:>7}/{ai_results['total']}")
        print("-" * 80)
        improvement = ai_results['accuracy'] - baseline_results['accuracy']
        improvement_pct = (improvement / baseline_results['accuracy'] * 100) if baseline_results['accuracy'] > 0 else 0
        print(f"{'Cải thiện':<35} {improvement:>+14.2f}% ({improvement_pct:+.1f}%)")
        print("=" * 80 + "\n")
    
    print("\n✅ HOÀN TẤT!")
    print(f"🎯 Độ chính xác AI: {ai_results['accuracy']:.2f}%")
    print(f"📊 Model sử dụng: {ai_results['model_used']}")
    print(f"💾 Kết quả đã lưu: test_results_ai.json\n")


if __name__ == "__main__":
    main()
