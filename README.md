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

Sisteminizde [Ollama](https://ollama.com/)'nın yüklü ve çalışır durumda olması gerekmektedir.

Gerekli modelleri indirin:
```bash
ollama pull all-minilm
ollama pull qwen2.5:7b
