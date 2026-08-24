
import os
import tempfile
import gradio as gr
from langchain_community.document_loaders import PyPDFLoader, TextLoader, Docx2txtLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

rag_chain = None

def process_documents(files):
    global rag_chain
    if not files:
        return "⚠️ Lütfen en az bir dosya yükleyin!"
    
    all_docs = []
    for file in files:
        file_path = file.name
        file_ext = os.path.splitext(file_path)[1].lower()
        
        if file_ext == ".pdf":
            loader = PyPDFLoader(file_path)
        elif file_ext == ".docx":
            loader = Docx2txtLoader(file_path)
        elif file_ext == ".txt":
            loader = TextLoader(file_path, encoding="utf-8")
        else:
            continue
            
        docs = loader.load()
        all_docs.extend(docs)

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )
    splits = text_splitter.split_documents(all_docs)

    embeddings = OllamaEmbeddings(model="all-minilm")
    vectorstore = Chroma.from_documents(splits, embeddings)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

    # Ekran kartını yormayan, ışık hızında 7B modeli
    llm = OllamaLLM(model="qwen2.5:7b")
    
    prompt = ChatPromptTemplate.from_template(
        "Sen bilgileri anlaşılır, düzenli ve akıcı bir şekilde öğreten uzman bir eğitmensin.\n\n"
        "GÖREV:\n"
        "Sana verilen belge içeriğini incele ve kullanıcının sorusunu mükemmel bir Türkçe ile yanıtla.\n\n"
        "YAZIM VE FORMAT KURALLARI:\n"
        "1. KUSURSUZ TÜRKÇE: Gramer ve yazım hatası yapma. Kelimeleri doğru türet.\n"
        "2. NET VE DÜZENLİ ANLATIM: Karışık veya karmaşık cümleler kurma. Okuyanın tek seferde anlayacağı sade bir dil kullan.\n"
        "3. GÖRSEL DÜZEN: Cevabı doğrudan ana başlıklara, alt maddelere ve kısa paragraflara bölerek sun.\n"
        "4. DETAYLI AÇIKLAMA: Konuları yüzeysel geçme, ne anlama geldiklerini net bir şekilde açıkla.\n\n"
        "Belge İçeriği:\n{context}\n\n"
        "Soru: {input}"
    )

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    rag_chain = (
        {"context": retriever | format_docs, "input": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    return "✅ Belgeler yüksek performanslı yapay zeka hafızasına alındı!"

def respond(message, history):
    global rag_chain
    if rag_chain is None:
        return "⚠️ Lütfen önce sol panelden belge yükleyip 'Belgeleri İşle' butonuna basın!"
    
    response = rag_chain.invoke(message)
    return response

with gr.Blocks(theme=gr.themes.Soft(primary_hue="emerald", neutral_hue="slate")) as demo:
    with gr.Row():
        with gr.Column(scale=1):
            file_output = gr.Files(label="📁 Belgelerinizi Yükleyin", file_types=[".pdf", ".docx", ".txt"])
            process_btn = gr.Button("🚀 Belgeleri İşle", variant="primary")
            status_output = gr.Textbox(label="Sistem Durumu", interactive=False, placeholder="Belge bekleniyor...")
            
        with gr.Column(scale=3):
            chatbot = gr.ChatInterface(
                fn=respond,
                textbox=gr.Textbox(placeholder="Belgenizle ilgili bir soru sorun...", container=False, scale=7),
            )

    process_btn.click(process_documents, inputs=[file_output], outputs=[status_output])

if __name__ == "__main__":
    demo.launch()