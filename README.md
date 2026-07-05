# 🧠 MNIST Digit Recognition Web App

A Flask-based Machine Learning web application that recognizes handwritten digits (0–9) using a TensorFlow/Keras model trained on the MNIST dataset. Users can draw a digit on an interactive canvas and receive an instant prediction from the AI model.

---

## 📖 Overview

The **MNIST Digit Recognition Web App** demonstrates the complete machine learning workflow, from training a deep learning model to deploying it as an interactive web application.

The model is trained on the **MNIST handwritten digits dataset** and integrated into a Flask backend. Users can draw digits directly in the browser, and the application preprocesses the drawing before sending it to the trained model for prediction.

This project was developed during my **Machine Learning Internship at Arch Technologies**, where I gained practical experience in building and deploying AI-powered web applications.

---

## ✨ Features

* 🎨 Interactive drawing canvas
* 🤖 Real-time handwritten digit prediction
* 🧠 TensorFlow/Keras trained model
* 🌐 Flask backend
* 🖼️ Image preprocessing before prediction
* ⚡ Fast and lightweight user interface
* 📱 Simple and responsive design

---

## 🛠️ Technologies Used

* Python
* TensorFlow
* Keras
* Flask
* NumPy
* OpenCV
* Pillow (PIL)
* HTML5
* CSS3
* JavaScript

---

## 📂 Project Structure

```text
MNIST-Digit-Recognition/
│
├── app.py
├── train.py
├── mnist_model.keras
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/uzaircodespace/MNIST-Digit-Recognition.git
```

### 2. Open the project

```bash
cd MNIST-Digit-Recognition
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install tensorflow flask numpy pillow opencv-python
```

---

## ▶️ Run the Project

Train the model (first time only):

```bash
python train.py
```

Start the Flask application:

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

Draw a handwritten digit and click **Predict** to view the AI model's prediction.

---

## 🔍 How It Works

1. Train the model using the MNIST dataset.
2. Save the trained model (`mnist_model.keras`).
3. Launch the Flask web server.
4. Draw a digit on the HTML canvas.
5. Convert the drawing into a grayscale image.
6. Preprocess and resize the image to 28×28 pixels.
7. Pass the processed image to the trained model.
8. Display the predicted digit instantly.

---

## 📈 Future Improvements

* Improve accuracy using a CNN model
* Display prediction confidence scores
* Support uploaded images
* Mobile-friendly interface
* Online deployment using Render or Railway

---

## 👨‍💻 Author

**Uzair Ahmad Khan**

* GitHub: https://github.com/uzaircodespace
* LinkedIn: https://www.linkedin.com/in/uzair-khan-4661913a0/

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub. Your support is appreciated and motivates me to continue building and sharing more projects.
