# Virtual Fashion Try-On — Deep Learning & Generative AI

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://python.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-DeepLab%20%2B%20SD-8B5CF6)](https://pytorch.org/)
[![Django](https://img.shields.io/badge/Django-5.2.6-10B981?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Docker](https://img.shields.io/badge/Docker-Ready-06B6D4?logo=docker&logoColor=white)](Dockerfile)
[![License: MIT](https://img.shields.io/badge/License-MIT-64748B)](LICENSE)

An end-to-end **AI-powered virtual fashion fitting system** built during a Deep Learning Computer Vision internship at **Technocolabs**. Upload an upper-body portrait and describe any garment in natural language — the pipeline segments body regions with **DeepLab + self-correction**, synthesizes prompt-guided apparel using **Stable Diffusion**, and blends the result seamlessly through a **Django 5.2** web application.

<p align="center">
  <img src="assets/demo.gif" alt="Virtual Fashion Try-On Live Pipeline Demo" width="720" />
</p>

---

## Pipeline Architecture

```text
Subject Portrait + Text Prompt
   │
   ├─► 1. Human Body Parsing       (src/models/human_parser.py — DeepLabV3+ with self-correction)
   ├─► 2. Text-to-Garment Synthesis (src/models/garment_generator.py — Stable Diffusion inpainting)
   ├─► 3. Virtual Try-On Blending  (src/models/virtual_tryon.py — Mask-guided alignment & edge blending)
   └─► 4. Web Portal & History     (webapp/ — Django 5.2, async background jobs, user profiles)
```

---

## Core Capabilities

- **Human Body Parsing**: Multi-class semantic body segmentation (hair, face/skin, upper-garment mask, arms) with automated mask refinement.
- **Prompt-Driven Garment Synthesis**: Generate tailored jackets, dresses, knitwear, and streetwear directly from natural language descriptions via Stable Diffusion.
- **Mask-Guided Virtual Try-On**: Preserves identity, facial details, folded arms, and lighting folds while replacing only the target clothing region.
- **Full-Stack Django Web Portal**: Includes authentication, interactive outfit templates, async background generation, fallback demo mode, and user try-on history.
- **Complete Training Infrastructure**: Modular PyTorch training loop, custom losses, and evaluation metrics under `src/training/`.

---

## Quick Start

### Local Setup

```bash
git clone https://github.com/SkikriHassane01/Deep-Learning-Driven-Virtual-Fashion-Fitting-Final.git
cd Deep-Learning-Driven-Virtual-Fashion-Fitting-Final

python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cd webapp
python manage.py migrate
python manage.py runserver
```

Visit **http://localhost:8000** in your browser.

### Docker Deployment

```bash
docker build -t virtual-fashion-tryon .
docker run -p 8000:8000 \
  -e DJANGO_DEBUG=False \
  -e DJANGO_SECRET_KEY="replace-with-secure-key" \
  virtual-fashion-tryon
```

---

## Configuration

Environment variables supported by [`webapp/virtual_tryon/settings.py`](webapp/virtual_tryon/settings.py):

| Variable | Default | Purpose |
|---|---|---|
| `DJANGO_SECRET_KEY` | dev fallback key | Cryptographic signing key (override in production) |
| `DJANGO_DEBUG` | `True` | Toggle Django debug mode |
| `DJANGO_ALLOWED_HOSTS` | `*` | Comma-separated list of allowed hostnames |
| `HUMAN_PARSER_MODEL_PATH` | `model/human_parser_model.pth` | Path to trained DeepLab checkpoint |

---

## Technology Stack

| Layer | Technologies |
|---|---|
| **Deep Learning & CV** | PyTorch, DeepLabV3+, Stable Diffusion (`diffusers`), OpenCV, Pillow |
| **Web Backend** | Django 5.2.6, SQLite, Threaded Async Inference |
| **Frontend** | HTML5, Bootstrap 5, Glassmorphism CSS3, Vanilla JS |
| **Packaging** | Docker, Gunicorn |

---

## Repository Structure

```text
├── src/
│   ├── models/        # human_parser.py, garment_generator.py, virtual_tryon.py
│   ├── training/      # trainer.py, losses.py, metrics.py
│   ├── inference/     # predictor.py
│   └── utils/         # config.py, data_loader.py, image_processing.py, visualization.py
├── webapp/
│   ├── virtual_tryon/ # Django project settings & routing
│   ├── tryon_app/     # Views, models, AI service integration & tests
│   ├── templates/     # Home, generator studio, results & auth templates
│   └── static/        # EternaCloud glassmorphism CSS, JS & hero portrait
├── docs/              # Setup, deep learning theory & dataset guides
├── assets/demo.gif    # Interactive pipeline walkthrough
├── Dockerfile
└── requirements.txt
```

---

## License

MIT License — see [LICENSE](LICENSE).
