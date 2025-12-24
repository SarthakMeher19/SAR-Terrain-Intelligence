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
SAR-Terrain-Intelligence/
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
├── images/                 # README screenshots (SAR input & outputs)
└── README.md               # Project Documentation
```
## ⚙️ Installation & Setup

### Prerequisites

* Node.js (v16+)
* Python (v3.10+)
* Git

### 1. Clone the Repository

```bash
git clone https://github.com/SarthakMeher19/SAR-Terrain-Intelligence.git
cd SAR-Terrain-Intelligence
```
### 2. Backend Setup

Navigate to the server directory and set up the Python environment.
```bash
pip install -r requirements.txt
cd server
echo "CORS_ORIGIN=http://localhost:3000" > .env
```
⚠️ **Important**

Model files are too large for GitHub. Download them from:  
🔗 https://drive.google.com/drive/folders/1S2JegTj9M-TdvmLkPkOhdvlvco_ZfaHt?usp=sharing

Place the following files in the `server/models/` directory:

- `generator_epoch_50.keras`
- `classification.keras`

Run the server:
```bash
python app.py
# Server will start on http://localhost:5000
```
### 3. Frontend Setup

Open a new terminal and navigate to the client directory.
```bash
cd client

# Install packages
npm install

# Start Development Server
npm run dev

```
The application will launch at http://localhost:3000.

## 📊 Evaluation Metrics

The colorization model was evaluated after **50 epochs** of training on the **Sentinel-1 dataset**.

| Metric | Score | Description |
|------|------|-------------|
| **PSNR** | 15.44 dB | Peak Signal-to-Noise Ratio (Higher is better) |
| **SSIM** | 0.32 | Structural Similarity Index (Higher is better) |
| **LPIPS** | 0.55 | Perceptual similarity (Lower is better) |

> **Note:** GAN training is ongoing. Significant visual improvements are typically observed after **150+ epochs**.

## 📸 Screenshots

| Original SAR Input | Colorized Output | Classification Result |
|------------------|----------------|----------------------|
| ![SAR Input](images/sar_input.png) | ![Colorized Output](images/colorized_output.png) | **Urban (99.7%)** |

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository.  
2. Create a feature branch (`git checkout -b feature/AmazingFeature`).  
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`).  
4. Push to the branch (`git push origin feature/AmazingFeature`).  
5. Open a Pull Request.

---

## 📝 License

Distributed under the **MIT License**. See `LICENSE` for more information.

---

## 👤 Authors

- **Sarthak Meher**  
  GitHub: https://github.com/SarthakMeher19  
  LinkedIn: https://www.linkedin.com/in/sarthak-meher/

- **Tanvi Kamath**

- **Pratham Jain**

- **Tia Shah**
