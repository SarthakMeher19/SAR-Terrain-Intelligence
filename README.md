# 🛰️ SAR-Terrain-Intelligence

**SAR-Terrain-Intelligence** is a full-stack deep learning application designed to bridge the gap between Synthetic Aperture Radar (SAR) imagery and human interpretability.

It implements a dual-stage AI pipeline:

1.  **Terrain Classification:** Identifies land cover types with high precision.
2.  **Image Colorization:** Translates grayscale SAR speckle patterns into realistic optical RGB images using Generative Adversarial Networks (GANs).

## 🚀 Key Features

* **Dual-Model Pipeline:** Seamlessly integrates classification and generative tasks.
* **High-Accuracy Classification:** **93.4% accuracy** on SAR terrain classification using a fine-tuned ResNet50V2.
* **Generative Colorization:** Uses a **Conditional GAN (Pix2Pix)** with a U-Net generator and PatchGAN discriminator to reconstruct optical features from SAR data.
* **Interactive Dashboard:** Modern, responsive **React (Vite)** frontend for drag-and-drop image analysis.
* **Real-Time Inference:** Production-ready **Flask** backend serving multiple models simultaneously.

## 🏗️ Architecture

The system consists of two distinct deep learning models served via a unified API:

### 1. Classification Head (ResNet50V2)

* **Architecture:** Deep Residual Network (50 layers) pre-trained on ImageNet.
* **Custom Head:** Global Average Pooling → Dropout (0.5) → Dense (Softmax).
* **Classes:** Agriculture, Barrenland, Grassland, Urban.
* **Performance:** 93.4% Test Accuracy.

### 2. Colorization Head (cGAN / Pix2Pix)

* **Generator:** U-Net architecture with skip connections to preserve high-frequency structural details (edges, boundaries).
* **Discriminator:** PatchGAN classifier that assesses realism at the scale of local image patches (30 x 30).
* **Loss Function:** Composite of Adversarial Loss (BCE) + L1 Reconstruction Loss.

## 🛠️ Tech Stack

| Component | Technologies |
| :--- | :--- |
| **Deep Learning** | TensorFlow, Keras, OpenCV, NumPy |
| **Backend API** | Flask, Flask-CORS, Python-Dotenv |
| **Frontend** | React (Vite), TypeScript, Tailwind CSS |
| **Training** | Google Colab (T4 GPU), Jupyter Notebooks |

## 📂 Project Structure

```text
SAR Image Classification & Colorization/
├── assets/                 # General project assets
├── checkpoints/            # Saved model checkpoints during training
├── client/                 # React Frontend Application
│   ├── public/             # Static public assets
│   └── src/
│       ├── components/     # Reusable UI components
│       └── styles/         # Global styles and Tailwind configs
├── model/                  # Deep Learning Training Environment
│   ├── data/               # Dataset directory
│   │   ├── archive/        # v_2 dataset (Agri, Barrenland, Grassland, Urban)
│   │   ├── colorization/   # Paired datasets (Gray SAR inputs / Color targets)
│   │   ├── test/           # Test split
│   │   └── train/          # Training split
│   └── src/                # Model training source code and notebooks
├── server/                 # Flask Backend API
│   ├── models/             # Production .keras model files
│   ├── outputs/            # Generated colorized images
│   └── uploads/            # Temporary storage for user uploaded files
└── README.md               # Project Documentation