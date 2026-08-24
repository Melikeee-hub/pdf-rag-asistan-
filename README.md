# 📄 Yerel LLM Destekli Belge Asistanı (RAG Pipeline)

Bu proje, kullanıcıların yüklediği PDF, DOCX ve TXT formatındaki belgeler üzerinden soru-cevap yapabilmesini sağlayan, **tamamen yerel (local)** çalışan bir Yapay Zeka Asistanıdır. 

Sistem, verilerin gizliliğini korumak amacıyla harici bir API'ye ihtiyaç duymadan **Ollama** altyapısını ve **RAG (Retrieval-Augmented Generation)** mimarisini kullanır.

---

## 🚀 Özellikler

- **Çoklu Format Desteği:** PDF, DOCX ve TXT belgelerini yükleme ve işleme.
- **Akıllı Metin Parçalama:** `RecursiveCharacterTextSplitter` ile belgeleri optimize edilmiş metin bloklarına bölme.
- **Vektör Veritabanı:** `ChromaDB` ile yüksek hızlı anlamsal arama (Semantic Search).
- **Yerel Gömme ve Dil Modeli:** 
  - **Embedding Model:** `all-minilm`
  - **LLM:** `qwen2.5:7b` (Ollama üzerinden)
- **Kullanıcı Dostu Arayüz:** `Gradio` tabanlı hızlı ve etkileşimli sohbet arayüzü.

---

## 🛠️ Kurulum ve Çalıştırma

### 1. Gereksinimler

Sisteminizde Ollama'nın (https://ollama.com/) yüklü ve çalışır durumda olması gerekmektedir.

Gerekli modelleri indirin:
- `ollama pull all-minilm`
- `ollama pull qwen2.5:7b`

### 2. Bağımlılıkların Yüklenmesi

Gerekli Python kütüphanelerini yükleyin:
- `pip install gradio langchain langchain-community langchain-ollama chromadb pypdf docx2txt`

### 3. Uygulamanın Başlatılması

Uygulamayı çalıştırmak için:
- `python uygulama.py`

Uygulama başladıktan sonra terminalde çıkan yerel adrese (`http://127.0.0.1:7860`) tarayıcınızdan erişebilirsiniz.

---

## 🖥️ Kullanım Adımları

1. Sol paneldeki yükleme alanından belgenizi (PDF/DOCX/TXT) seçin.
2. **🚀 Belgeleri İşle** butonuna tıklayarak belgenizi vektör veritabanına aktarın.
3. Sağ taraftaki sohbet penceresinden belgenizle ilgili sorular sorarak detaylı yanıtlar alın!
