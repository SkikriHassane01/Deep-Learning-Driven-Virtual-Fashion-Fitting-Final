# 👗 Virtual Fashion Try-On

A professional **AI-powered virtual fashion try-on system** that enables users to visualize clothing on themselves through advanced computer vision and generative AI. The system combines human body parsing, garment generation, and virtual try-on synthesis to create realistic fashion previews.

![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)
![Django Version](https://img.shields.io/badge/django-5.2.6-green.svg)

---

## 🎯 What is This?

Upload a photo of yourself and a prompt of the clothing, and our AI will show you how the clothes would look on you.

---

## ✨ Features

## ✨ Core Features
1. **Human Body Parsing**: Advanced segmentation using DeepLab-style architecture with self-correction
2. **Text-to-Garment Generation**: AI-powered clothing generation from text descriptions using Stable Diffusion
3. **Virtual Try-On Synthesis**: Realistic blending of generated garments with user photos
4. **Web Interface**: Professional Django-based web application
5. **Model Training Pipeline**: Complete training infrastructure for all AI components
---

## 🚀 Quick Start

### 1. Install Python Requirements

```bash
# Clone the repository
git clone <your-repo-url>
cd FinalVirtual_fashion

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Set Up Database

```bash
cd webapp
python manage.py migrate
```

### 3. Run the Application

```bash
python manage.py runserver
```

Visit: **http://localhost:8000**

---

## 🔧 Configuration

### Basic Settings (settings.py)

```python
# Maximum upload size
FILE_UPLOAD_MAX_MEMORY_SIZE = 10MB

# Media files location
MEDIA_ROOT = BASE_DIR / 'media'

# AI model path
MODEL_ROOT = BASE_DIR.parent / 'model'
```
---

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| **Backend** | Django 5.2.6 |
| **AI/ML** | PyTorch |
| **Frontend** | HTML5, CSS3, JavaScript |
| **Database** | SQLite
| **Image Processing** | Pillow (PIL) |
| **Server** | Django Dev Server / Gunicorn |

## 📋 Usage

### Web Interface
1. Navigate to the web application
2. Upload a clear upper-body photo
3. Enter a text description of desired clothing
4. Click "Generate" to create virtual try-on
5. Download or share your result

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## ⭐ Star This Project

If you find this project useful, please consider giving it a star on GitHub!

---

## Quick Command Reference

```bash
# Setup
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt

# Database
python manage.py migrate
python manage.py createsuperuser

# Run
python manage.py runserver

# Test
python manage.py test

# Deploy
python manage.py collectstatic
```

## key concepts used in this project 
- Semantic segmentation
- Human pose estimation
- Generative adversarial networks
- Diffusion models
- Image inpainting