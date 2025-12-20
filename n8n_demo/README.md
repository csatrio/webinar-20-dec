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

## 2. Otomatisasi Konten Media Sosial Berbasis AI (Google Sheets -> AI -> Buffer)

### 📱 Deskripsi Workflow
Workflow ini secara otomatis menghasilkan dan menjadwalkan konten media sosial di berbagai platform menggunakan AI, berdasarkan kalender konten Anda di Google Sheets.

### 🚀 Cara Kerja:
1.  **Trigger Harian**: Berjalan setiap hari pukul 09.00 untuk memeriksa kalender konten Anda.
2.  **Baca Google Sheets**: Membaca topik yang dijadwalkan dari spreadsheet.
3.  **Generasi Konten AI**: Menggunakan OpenAI untuk menghasilkan konten spesifik untuk setiap platform (Twitter, LinkedIn, Instagram).
4.  **Generasi Gambar**: Membuat gambar pendukung menggunakan DALL-E.
5.  **Penjadwalan Otomatis**: Menjadwalkan postingan melalui Buffer atau Hootsuite.
6.  **Update Status**: Memperbarui spreadsheet dengan status postingan terbaru.
7.  **Analitik**: Melacak metrik interaksi dan performa secara otomatis.

### 🛠 Persyaratan Pengaturan:
- **Google Sheets**: Dengan template kalender konten (Tanggal, Topik, Platform, dll).
- **OpenAI API Key**: Akses ke GPT-4 dan DALL-E.
- **Buffer/Hootsuite**: Akun untuk menjadwalkan postingan ke media sosial.
- **Akses API Media Sosial**: Kredensial untuk platform yang digunakan.
- **Google Drive**: Untuk penyimpanan aset gambar yang dihasilkan.

### ⚙️ Opsi Kustomisasi:
- Sesuaikan waktu dan frekuensi posting harian.
- Kustomisasi prompt AI agar sesuai dengan *brand voice* Anda.
- Tambahkan platform sosial lainnya sesuai kebutuhan.
- Modifikasi tipe dan format konten (misal: hanya teks atau menyertakan video).
- Integrasikan riset hashtag dan tren terkini.

### 🎯 Sangat Cocok Untuk:
- **Tim Pemasaran**: Mengelola banyak akun dengan lebih efisien.
- **Content Creator**: Menjaga konsistensi jadwal posting.
- **Bisnis Kecil**: Mengotomatiskan kehadiran media sosial tanpa tim khusus.
- **Agensi**: Mempermudah pengelolaan konten untuk berbagai klien.

### Cara Import Workflow:
1.  Buka n8n di browser ([http://localhost:5678](http://localhost:5678)).
2.  Klik menu **Workflows** > **Import from File**.
3.  Pilih file `workflow.json` yang ada di folder ini.
4.  Sesuaikan kredensial (Google Sheets, OpenAI, & Buffer) pada node yang bertanda merah atau memiliki peringatan.

---
### Sumber Daya Tambahan:
- **Cara Menghubungkan n8n ke Google Sheets**: [Panduan Hostinger](https://www.hostinger.com/id/tutorial/cara-menggunakan-n8n-dengan-google-sheets)
- **Template Workflow Asli**: [n8n Template 7517](http://localhost:5678/templates/7517)
- **Cara Membuat OpenAI API Key**: [Panduan Codecademy](https://www.codecademy.com/article/creating-an-openai-api-key)