# RAG Chatbot dengan Streamlit dan LangChain

Proyek ini mengimplementasikan chatbot RAG (Retrieval-Augmented Generation) sederhana yang dirancang untuk tanya jawab dengan dokumen pribadi (PDF dan Teks). Proyek ini menggunakan stack berikut:
- **Frontend**: [Streamlit](https://streamlit.io/)
- **Orchestration**: [LangChain](https://www.langchain.com/)
- **Embeddings & LLM**: OpenAI API
- **Vector Store**: [FAISS](https://github.com/facebookresearch/faiss)

## Fitur
1. **Data Ingestion**: Dukungan untuk unggah file PDF dan Teks.
2. **Chunking**: Menggunakan `RecursiveCharacterTextSplitter` untuk pengambilan konteks yang optimal.
3. **Vector Store**: Menggunakan FAISS untuk pencarian kemiripan (similarity search) dalam memori yang efisien.
4. **Retrieval**: Terintegrasi dengan retrieval chain LangChain untuk memberikan jawaban yang berbasis konteks.
5. **UI**: Antarmuka chat yang bersih dengan inspeksi dokumen sumber.

## Prasyarat
- Python 3.9+
- OpenAI API Key

## Instruksi Setup

### 1. Salin Proyek
Pastikan Anda memiliki file berikut di direktori proyek Anda:
- `app.py`: Aplikasi utama Streamlit.
- `requirements.txt`: Dependensi proyek.
- `.env`: Variabel lingkungan (lihat di bawah).

### 2. Konfigurasi Variabel Lingkungan
Buat file `.env` di direktori root dan tambahkan OpenAI API key Anda:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Instal Dependensi
Disarankan untuk menggunakan virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # Di Windows, gunakan `.venv\Scripts\activate`
pip install -r requirements.txt
```

### 4. VS Code: Auto-activate `.venv` (recommended) 🔧
Jika Anda menggunakan **Visual Studio Code**, saya sudah menambahkan workspace settings agar terminal terintegrasi otomatis mengenali dan mengaktifkan `.venv` pada setiap sesi terminal baru.

- Pengaturan penting ditambahkan di `.vscode/settings.json`:
  - `python.defaultInterpreterPath`: `${workspaceFolder}/.venv/bin/python`
  - `python.terminal.activateEnvironment`: `true`

Jika terminal tidak otomatis mengaktifkan venv:
1. Pastikan ekstensi **Python** (`ms-python.python`) terpasang.
2. Klik status bar Python di VS Code, pilih interpreter yang menunjuk ke `.venv`.
3. Buka terminal baru (Terminal → New Terminal) — environment seharusnya aktif.

Jika Anda ingin membuat `.venv` sekarang:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```


## Cara Menjalankan

### 1. Jalankan Aplikasi
Jalankan server Streamlit:
```bash
streamlit run app.py
```

### 2. Menggunakan Chatbot
1. **Sidebar**: Unggah file PDF atau TXT menggunakan pengunggah file.
2. **Proses**: Klik tombol **"Process File"** untuk membagi (chunk) dan melakukan embedding pada dokumen.
3. **Chat**: Setelah selesai diproses, ketik pertanyaan Anda di input chat di bagian bawah.
4. **Sumber**: Klik **"View Source Documents"** di bawah jawaban untuk melihat bagian dokumen mana yang digunakan untuk menjawab.

---

## Demo n8n (Workflow Otomatisasi AI)

Folder `n8n_demo` berisi contoh alur kerja (workflow) n8n yang mengintegrasikan AI untuk pemrosesan email secara otomatis.

### Isi Folder `n8n_demo`:
- `README.md`: Panduan teknis setup n8n menggunakan Docker (Bahasa Indonesia).
- `workflow.json`: Contoh workflow (Receive Email -> Analyze Sentiment -> Summarize -> Send Report).

### Cara Setup Cepat:
1. **Jalankan n8n via Docker**:
   ```bash
   docker run -d \
     --name n8n_ai \
     -p 5678:5678 \
     -v n8n_data:/home/node/.n8n \
     -e N8N_SECURE_COOKIE=false \
     n8nio/n8n
   ```
2. **Akses**: Buka [http://localhost:5678](http://localhost:5678).
3. **Impor**: Gunakan fitur **Import from File** di n8n dan pilih `n8n_demo/workflow.json`.

---

## Verifikasi
Anda dapat memverifikasi fungsionalitas backend dengan menjalankan:
```bash
python test_rag.py
```
Skrip ini menjalankan tes cepat dengan mengolah file teks dummy dan melakukan pemeriksaan pengambilan (retrieval).

## Troubleshooting
- **API Key Error**: Pastikan `OPENAI_API_KEY` sudah diatur dengan benar di `.env`.
- **Import Errors**: Pastikan Anda telah mengaktifkan virtual environment dan menjalankan `pip install -r requirements.txt`.
- **FAISS/ChromaDB**: Proyek ini menggunakan `faiss-cpu` untuk kemudahan instalasi dan stabilitas di berbagai lingkungan.
