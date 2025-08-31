# Chat_Pdf_Rag

Chào mừng bạn đến với dự án **Chat_Pdf_Rag** – một ứng dụng chatbot sử dụng mô hình **Retrieval-Augmented Generation (RAG)** để tương tác với nội dung trong các tệp PDF. Bạn có thể tải lên một hoặc nhiều tệp PDF và đặt câu hỏi để nhận được câu trả lời chi tiết dựa trên nội dung của chúng.

## 🚀 Tính năng

- **Tải lên PDF**: Hỗ trợ tải lên một hoặc nhiều tệp PDF để xử lý.
- **Trích xuất văn bản**: Tự động trích xuất văn bản từ các tệp PDF đã tải lên.
- **Phân mảnh văn bản**: Chia nhỏ văn bản thành các đoạn nhỏ để xử lý hiệu quả hơn.
- **Tạo vector store**: Sử dụng FAISS để tạo cơ sở dữ liệu vector từ các đoạn văn bản, cho phép truy vấn nhanh chóng và chính xác.
- **Giao diện trò chuyện**: Tích hợp mô hình RAG để tạo ra các câu trả lời dựa trên nội dung của các tệp PDF đã tải lên.

## 🧰 Công nghệ sử dụng

- **Ngôn ngữ lập trình**: Python
- **Giao diện người dùng**: Streamlit
- **Thư viện PDF**: PyPDF2
- **Khung RAG**: Langchain
- **Cơ sở dữ liệu vector**: FAISS
- **Mô hình ngôn ngữ lớn (LLM)**: Gemini (hoặc mô hình khác tùy thuộc vào cấu hình)

## 📦 Cài đặt và sử dụng

### 1. Clone repository

```bash
git clone https://github.com/long01032000/Chat_Pdf_Rag.git
cd Chat_Pdf_Rag
