# 📸 Foto Kita Blur ✌️

> **Peace Gesture + Blur Effect + Background Music**
> Sebuah aplikasi Python yang mendeteksi gesture **Peace (✌️)** menggunakan **MediaPipe**. Saat gesture terdeteksi, tampilan kamera akan berubah menjadi blur secara real-time, sementara musik diputar sejak aplikasi dimulai.

---

## ✨ Preview

|      Normal      |         Peace Detected         |
| :--------------: | :----------------------------: |
| 📷 Kamera Normal | 🌫️ Seluruh layar menjadi blur |

---

## 🚀 Features

* 🎥 Real-time webcam menggunakan OpenCV
* ✋ Deteksi tangan dengan MediaPipe
* ✌️ Mendeteksi gesture **Peace**
* 🌫️ Gaussian Blur otomatis saat gesture terdeteksi
* 🎵 Musik diputar otomatis ketika aplikasi dibuka

---

## 📁 Project Structure

```text
foto-kita-blur/
│
├── blur.py               
├── fotokitablur.wav      
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🛠️ Requirements

* Python 3.10+
* Webcam
* Windows (menggunakan `winsound`)

---

## 📦 Installation

Clone repository

```bash
git clone https://github.com/GeTzu007/foto-kita-blur.git
```

Masuk ke folder project

```bash
cd foto-kita-blur
```

Install dependency

```bash
pip install -r requirements.txt
```

---

## ▶️ Run

```bash
python blur.py
```

---

## 🎮 How It Works

1. Jalankan aplikasi.
2. Musik akan diputar secara otomatis.
3. Webcam akan terbuka.
4. Tunjukkan gesture **Peace (✌️)** ke kamera.
5. Jika gesture dikenali:

   * Seluruh tampilan kamera akan menjadi blur.
6. Tekan **ESC** untuk keluar.

---

## 📚 Libraries Used

| Library   | Function                   |
| --------- | -------------------------- |
| OpenCV    | Webcam & image processing  |
| MediaPipe | Hand landmark detection    |
| Winsound  | Background music (Windows) |

---

## ⚙️ Dependencies

```text
opencv-python
mediapipe
```

---

## 💡 Future Improvements

* 🎯 Blur hanya pada wajah
* 😊 Deteksi lebih banyak gesture
* 🎵 Playlist musik
* 🖼️ Efek visual tambahan
* 📸 Tombol screenshot otomatis

---

## 👨‍💻 Author

**Muhamad Leon Fadilah**

* GitHub: https://github.com/GeTzu007

---

## ⭐ Support

Jika project ini bermanfaat, jangan lupa berikan ⭐ pada repository ini.

Happy Coding! 🚀
