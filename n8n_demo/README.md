# Panduan Setup n8n dengan Docker & AI Workflow

Ini adalah panduan teknis untuk menyiapkan n8n menggunakan Docker serta contoh JSON workflow sederhana yang mengintegrasikan AI.

## 1. Setup n8n Menggunakan Docker

Menjalankan n8n di Docker adalah cara paling efisien untuk development di lokal maupun server.

### Langkah-langkah:

1.  **Pull Image dari Docker Hub**
    Buka terminal/command prompt dan jalankan perintah:
    ```bash
    docker pull n8nio/n8n
    ```

2.  **Jalankan Container**
    Gunakan perintah berikut untuk menjalankan n8n. Kita akan menggunakan volume agar data workflow Anda tidak hilang saat container dihentikan.

    ```bash
    docker run -d \
      --name n8n_ai \
      -p 5678:5678 \
      -v n8n_data:/home/node/.n8n \
      -e N8N_SECURE_COOKIE=false \
      n8nio/n8n
    ```

    *   `-d`: Berjalan di background.
    *   `-p 5678:5678`: Membuka akses n8n melalui port 5678.
    *   `-v n8n_data:/home/node/.n8n`: Menyimpan konfigurasi dan database internal n8n di volume Docker bernama `n8n_data`.

3.  **Akses n8n**
    Buka browser dan ketik: [http://localhost:5678](http://localhost:5678). Anda akan diminta membuat akun admin pertama kali.

## 2. Contoh Workflow AI (Email -> Summary)

File `workflow.json` yang disertakan dalam folder ini berisi contoh workflow otomatisasi:

1.  **Menerima Email**: Trigger saat ada email baru masuk (IMAP).
2.  **Analisis Sentimen**: Menggunakan AI untuk menentukan nada email.
3.  **Ringkasan**: Membuat ringkasan isi email.
4.  **Kirim Laporan**: Mengirimkan hasil analisis ke email tujuan.

### Cara Import Workflow:
1.  Buka n8n di browser.
2.  Klik menu **Workflows** > **Import from File**.
3.  Pilih file `workflow.json`.
4.  Sesuaikan kredensial (Email & OpenAI/AI Service) pada node yang bertanda merah.

### Sample Workflow
Cara Menghubungkan n8n ke Google Sheets
https://www.hostinger.com/id/tutorial/cara-menggunakan-n8n-dengan-google-sheets

Template Workflow yang dipakai
http://localhost:5678/templates/7517

OpenAI API Key
https://www.codecademy.com/article/creating-an-openai-api-key