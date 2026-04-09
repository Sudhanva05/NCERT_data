# 📚 NCERT Dataset Downloader

A Python tool to automatically download and organize NCERT textbooks (Class 1–10) using browser automation.

## 🚀 Features

* Downloads NCERT textbooks as ZIP files
* Extracts all chapter PDFs
* Organizes data by subject (Maths, Science, Social, EVS)
* Handles website restrictions using Playwright

## 🛠️ Setup

```bash
pip install playwright
playwright install
```

## ▶️ Run

```bash
python main.py
```

## 📂 Output Structure

```
ncert_data/
 ├── maths/
 ├── science/
 ├── social/
 ├── evs/
```

## ⚠️ Note

* Do not close the browser while the script is running
* Downloads may take time depending on network

## 💡 Use Cases

* Dataset creation for ML/AI
* Educational tools
* Offline access to NCERT books

---

Built using Python & Playwright 🚀
