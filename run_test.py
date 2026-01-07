"""
Chương trình đánh giá độ chính xác Intent Classification
Sử dụng câu hỏi test để so sánh với dữ liệu trong file Excel
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from intent_accuracy_checker import IntentAccuracyChecker

def main():
    print("\n" + "=" * 80)
    print("CHƯƠNG TRÌNH ĐÁNH GIÁ ĐỘ CHÍNH XÁC PHÂN LOẠI INTENT")
    print("=" * 80 + "\n")
    
    # Khởi tạo checker
    checker = IntentAccuracyChecker("data.xlsx")
    
    # Tên cột trong file Excel
    # Cột 'examples' chứa các câu hỏi mẫu
    # Cột 'document' chứa tên intent
    question_column = 'examples'
    intent_column = 'document'
    
    print(f"✓ Sử dụng cột câu hỏi: '{question_column}'")
    print(f"✓ Sử dụng cột intent: '{intent_column}'\n")
    
    # =====================================================================
    # BỘ CÂU HỎI TEST MẪU
    # =====================================================================
    # Dựa trên các examples trong file data.xlsx
    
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
    
    print("=" * 80)
    print(f"ĐÃ TẠO BỘ CÂU HỎI TEST: {len(test_questions)} câu hỏi")
    print("=" * 80)
    
    # Hiển thị danh sách câu hỏi test
    for i, q in enumerate(test_questions, 1):
        print(f"\n{i}. Câu hỏi: {q['question']}")
        print(f"   Intent mong đợi: {q['expected_intent']}")
    
    # Đánh giá độ chính xác
    results = checker.evaluate_test_set(
        test_questions, 
        question_column, 
        intent_column
    )
    
    # Lưu kết quả chi tiết
    checker.save_results(results, 'test_results_detailed.json')
    
    # Phân tích sai sót (nếu có)
    incorrect_results = [r for r in results['details'] if not r['is_correct']]
    
    if incorrect_results:
        print("\n" + "=" * 80)
        print("PHÂN TÍCH CÁC CÂU TRẢ LỜI SAI")
        print("=" * 80)
        
        for i, result in enumerate(incorrect_results, 1):
            print(f"\nLỗi {i}:")
            print(f"  Câu hỏi: {result['test_question']}")
            print(f"  Intent đúng: {result['expected_intent']}")
            print(f"  Intent dự đoán: {result['predicted_intent']}")
            print(f"  Độ tương đồng: {result['similarity']:.2%}")
    else:
        print("\n" + "=" * 80)
        print("HOÀN HẢO! Tất cả các câu hỏi đều được phân loại đúng!")
        print("=" * 80)
    
    print("\n" + "=" * 80)
    print("HOÀN TẤT")
    print("=" * 80)
    print(f"✓ Kết quả chi tiết đã được lưu vào: test_results_detailed.json")
    print(f"✓ Độ chính xác tổng thể: {results['accuracy']:.2f}%")
    print("=" * 80 + "\n")

if __name__ == "__main__":
    main()
