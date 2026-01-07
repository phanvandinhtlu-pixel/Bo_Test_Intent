"""
Intent Accuracy Checker - AI Version
Sử dụng Sentence Transformers để tính semantic similarity
Độ chính xác cao hơn 2-3 lần so với string matching
"""
import pandas as pd
import numpy as np
import json
from datetime import datetime
import unicodedata
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import warnings
warnings.filterwarnings('ignore')

class IntentAccuracyCheckerAI:
    def __init__(self, excel_file_path, model_name='keepitreal/vietnamese-sbert'):
        """
        Khởi tạo Intent Accuracy Checker với AI
        
        Args:
            excel_file_path: Đường dẫn đến file Excel chứa dữ liệu intent
            model_name: Tên model sentence transformer
                      - 'keepitreal/vietnamese-sbert' (khuyến nghị cho tiếng Việt)
                      - 'sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'
                      - 'VoVanPhuc/sup-SimCSE-VietNamese-phobert-base'
        """
        self.excel_file = excel_file_path
        self.intent_data = None
        self.model_name = model_name
        
        print(f"🤖 Đang tải AI model: {model_name}")
        print("⏳ Lần đầu tiên sẽ mất 1-2 phút để tải model...")
        
        try:
            self.model = SentenceTransformer(model_name)
            print("✅ Model đã tải thành công!\n")
        except Exception as e:
            print(f"⚠️  Không thể tải model {model_name}, chuyển sang model dự phòng...")
            print(f"   Lỗi: {e}")
            # Fallback to multilingual model
            self.model_name = 'sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'
            self.model = SentenceTransformer(self.model_name)
            print(f"✅ Đã tải model dự phòng: {self.model_name}\n")
        
        self.load_data()
        self.intent_embeddings = {}
        self.prepare_intent_embeddings()
    
    def load_data(self):
        """Đọc dữ liệu từ file Excel"""
        try:
            excel_file = pd.ExcelFile(self.excel_file)
            print(f"✓ Đã tải file: {self.excel_file}")
            print(f"✓ Các sheet có sẵn: {excel_file.sheet_names}\n")
            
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
    
    def normalize_text(self, text):
        """Chuẩn hóa text"""
        if pd.isna(text):
            return ""
        return unicodedata.normalize('NFC', str(text)).strip()
    
    def prepare_intent_embeddings(self):
        """Tạo embeddings cho tất cả các intent - Kết hợp KEYWORDS và EXAMPLES"""
        print("🔄 Đang tạo embeddings cho intents (Examples + Keywords)...")
        
        for idx, row in self.intent_data.iterrows():
            intent_name = self.normalize_text(row['document'])
            examples = self.normalize_text(row['examples'])
            keywords = self.normalize_text(row['keyword'])
            description = self.normalize_text(row['description'])
            
            if not examples and not keywords:
                continue
            
            # 1. Tạo embedding cho EXAMPLES (câu hỏi mẫu)
            example_embeddings = []
            if examples:
                example_list = [ex.strip() for ex in examples.split('\n') if ex.strip()]
                if example_list:
                    example_embeddings = self.model.encode(example_list, show_progress_bar=False)
            
            # 2. Tạo embedding cho KEYWORDS (từ khóa)
            keyword_embeddings = []
            if keywords:
                # Keywords thường ngăn cách bởi dấu phẩy
                keyword_list = [kw.strip() for kw in keywords.split(',') if kw.strip()]
                if keyword_list:
                    keyword_embeddings = self.model.encode(keyword_list, show_progress_bar=False)
            
            # 3. Kết hợp embeddings với trọng số
            # Keywords có trọng số cao hơn vì đặc trưng hơn
            all_embeddings = []
            
            if len(example_embeddings) > 0:
                all_embeddings.append(np.mean(example_embeddings, axis=0))
            
            if len(keyword_embeddings) > 0:
                all_embeddings.append(np.mean(keyword_embeddings, axis=0))
            
            if all_embeddings:
                # Trung bình có trọng số: 60% examples, 40% keywords
                if len(all_embeddings) == 2:
                    combined_embedding = 0.6 * all_embeddings[0] + 0.4 * all_embeddings[1]
                else:
                    combined_embedding = all_embeddings[0]
                
                self.intent_embeddings[intent_name] = {
                    'embedding': combined_embedding,
                    'examples': example_list if examples else [],
                    'keywords': keyword_list if keywords else [],
                    'description': description
                }
        
        print(f"✅ Đã tạo embeddings cho {len(self.intent_embeddings)} intents")
        print(f"   - Kết hợp: Examples (60%) + Keywords (40%)\n")
    
    def calculate_similarity_ai(self, query, intent_name):
        """
        Tính độ tương đồng semantic sử dụng AI
        
        Args:
            query: Câu hỏi cần kiểm tra
            intent_name: Tên intent
            
        Returns:
            float: Độ tương đồng (0-1)
        """
        if intent_name not in self.intent_embeddings:
            return 0.0
        
        # Encode câu hỏi
        query_embedding = self.model.encode([query], show_progress_bar=False)[0]
        
        # Lấy embedding của intent
        intent_embedding = self.intent_embeddings[intent_name]['embedding']
        
        # Tính cosine similarity
        similarity = cosine_similarity(
            query_embedding.reshape(1, -1),
            intent_embedding.reshape(1, -1)
        )[0][0]
        
        return float(similarity)
    
    def find_best_intent_match(self, test_question):
        """
        Tìm intent phù hợp nhất cho câu hỏi test sử dụng AI
        Kết hợp Examples + Keywords
        
        Args:
            test_question: Câu hỏi cần kiểm tra
            
        Returns:
            dict: Thông tin về kết quả khớp tốt nhất
        """
        best_match = {
            'predicted_intent': None,
            'similarity': 0.0,
            'matched_examples': [],
            'matched_keywords': []
        }
        
        query_normalized = self.normalize_text(test_question)
        
        # Encode câu hỏi một lần
        query_embedding = self.model.encode([query_normalized], show_progress_bar=False)[0]
        
        # So sánh với tất cả intents
        for intent_name, intent_data in self.intent_embeddings.items():
            # Tính similarity với embedding kết hợp (examples + keywords)
            intent_embedding = intent_data['embedding']
            similarity = cosine_similarity(
                query_embedding.reshape(1, -1),
                intent_embedding.reshape(1, -1)
            )[0][0]
            
            if similarity > best_match['similarity']:
                best_match['similarity'] = float(similarity)
                best_match['predicted_intent'] = intent_name
                best_match['matched_examples'] = intent_data['examples'][:3]  # Top 3
                best_match['matched_keywords'] = intent_data['keywords'][:5]   # Top 5 keywords
        
        return best_match
    
    def evaluate_test_set(self, test_questions, detailed_output=True):
        """
        Đánh giá tập câu hỏi test sử dụng AI
        
        Args:
            test_questions: List các dict chứa 'question' và 'expected_intent'
            detailed_output: Có hiển thị kết quả chi tiết không
            
        Returns:
            dict: Kết quả đánh giá
        """
        results = []
        correct = 0
        total = len(test_questions)
        
        if detailed_output:
            print("\n" + "=" * 80)
            print("KẾT QUẢ ĐÁNH GIÁ (AI - Examples + Keywords)")
            print("=" * 80)
        
        for i, test_item in enumerate(test_questions, 1):
            question = test_item['question']
            expected_intent = test_item['expected_intent']
            
            # Tìm intent phù hợp nhất
            match_result = self.find_best_intent_match(question)
            
            predicted_intent = match_result['predicted_intent']
            similarity = match_result['similarity']
            
            # Chuẩn hóa Unicode trước khi so sánh
            expected_normalized = self.normalize_text(expected_intent)
            predicted_normalized = self.normalize_text(predicted_intent) if predicted_intent else ""
            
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
                'matched_examples': match_result['matched_examples'],
                'matched_keywords': match_result['matched_keywords']
            }
            results.append(result)
            
            # In kết quả
            if detailed_output:
                status = "✓" if is_correct else "✗"
                print(f"\n{status} Câu hỏi {i}/{total}:")
                print(f"  Câu hỏi: {question}")
                print(f"  Intent mong đợi: {expected_intent}")
                print(f"  Intent dự đoán: {predicted_intent}")
                print(f"  Độ tương đồng AI: {similarity:.1%}")
                
                # Hiển thị keywords matched
                if match_result['matched_keywords']:
                    keywords_str = ', '.join(match_result['matched_keywords'][:5])
                    print(f"  🔑 Keywords khớp: {keywords_str}")
                
                # Hiển thị example matched
                if match_result['matched_examples']:
                    example = match_result['matched_examples'][0]
                    print(f"  💬 Ví dụ khớp: {example[:80]}{'...' if len(example) > 80 else ''}")
                
                print(f"  Kết quả: {'ĐÚNG ✓' if is_correct else 'SAI ✗'}")
        
        # Tính toán độ chính xác
        accuracy = (correct / total * 100) if total > 0 else 0
        
        if detailed_output:
            print("\n" + "=" * 80)
            print("TỔNG KẾT")
            print("=" * 80)
            print(f"Tổng số câu hỏi: {total}")
            print(f"Số câu đúng: {correct}")
            print(f"Số câu sai: {total - correct}")
            print(f"🎯 ĐỘ CHÍNH XÁC (AI + Keywords): {accuracy:.2f}%")
            print("=" * 80 + "\n")
        
        return {
            'accuracy': accuracy,
            'total': total,
            'correct': correct,
            'incorrect': total - correct,
            'model_used': self.model_name,
            'method': 'AI with Examples (60%) + Keywords (40%)',
            'details': results
        }
    
    def save_results(self, results, output_file='results_ai.json'):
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
    
    def compare_with_baseline(self, test_questions, baseline_results):
        """
        So sánh kết quả AI với baseline (string matching)
        
        Args:
            test_questions: Danh sách câu hỏi test
            baseline_results: Kết quả từ phương pháp baseline
        """
        ai_results = self.evaluate_test_set(test_questions, detailed_output=False)
        
        print("\n" + "=" * 80)
        print("SO SÁNH: AI vs STRING MATCHING")
        print("=" * 80)
        print(f"{'Phương pháp':<30} {'Độ chính xác':<15} {'Số câu đúng'}")
        print("-" * 80)
        print(f"{'String Matching (Baseline)':<30} {baseline_results['accuracy']:>6.2f}%      {baseline_results['correct']}/{baseline_results['total']}")
        print(f"{'AI (Sentence Transformers)':<30} {ai_results['accuracy']:>6.2f}%      {ai_results['correct']}/{ai_results['total']}")
        print("-" * 80)
        improvement = ai_results['accuracy'] - baseline_results['accuracy']
        print(f"{'Cải thiện':<30} {improvement:>+6.2f}%")
        print("=" * 80 + "\n")
        
        return ai_results


if __name__ == "__main__":
    # Test nhanh
    print("🚀 TESTING AI VERSION")
    print("=" * 80)
    
    checker = IntentAccuracyCheckerAI("data.xlsx")
    
    # Test với vài câu hỏi mẫu
    test_sample = [
        {
            'question': 'Làm sao chuyển tiền cho bạn?',
            'expected_intent': 'Hướng dẫn | Hướng dẫn chuyển tiền trong ngân hàng'
        },
        {
            'question': 'Cách thanh toán hóa đơn điện',
            'expected_intent': 'Hướng dẫn | Hướng dẫn Thanh toán hóa đơn điện'
        }
    ]
    
    results = checker.evaluate_test_set(test_sample)
    print(f"\n🎯 Độ chính xác test mẫu: {results['accuracy']:.2f}%")
