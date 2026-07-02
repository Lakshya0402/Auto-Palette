# Auto-Palette

Auto-Palette is a Python and Streamlit based AI design token generator. It takes an uploaded image, extracts dominant colors using MiniBatch K-Means clustering in LAB color space, and generates a clean light UI theme with CSS variables.

## Features

- Upload an image and preview it in the app
- Extract dominant colors from image pixels
- Use LAB color space for perceptual color clustering
- Apply MiniBatch K-Means for efficient palette extraction
- Show color percentages for each dominant color
- Generate semantic light-theme design tokens
- Generate CSS variables for frontend use
- Display a live theme preview card
- Calculate a palette quality score

## Tech Stack

- Python
- Streamlit
- Pillow
- NumPy
- scikit-learn
- scikit-image

## Project Structure

```txt
Auto-pallete/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── notebooks/
└── utils/
    ├── __init__.py
    ├── color_utils.py
    ├── css_generator.py
    ├── image_processing.py
    ├── pallete_extractor.py
    ├── scoring.py
    └── theme_generator.py
```

## How It Works

```txt
Uploaded image
    ↓
Image preprocessing
    ↓
RGB pixel extraction
    ↓
RGB to LAB color conversion
    ↓
MiniBatch K-Means clustering
    ↓
Dominant palette extraction
    ↓
Light theme generation
    ↓
CSS variable generation
    ↓
Palette scoring
```

## Generated Design Tokens

The app generates semantic light-theme colors such as:

```css
:root {
  --color-background: #f8fafc;
  --color-surface: #ffffff;
  --color-text: #111827;
  --color-muted: #64748b;
  --color-primary: #2563eb;
  --color-accent: #f97316;
  --color-border: #e2e8f0;
}
```

## Installation

Clone the repository and install dependencies:

```bash
pip install -r requirements.txt
```

## Run The App

From the project folder:

```bash
streamlit run app.py
```

Then open the local Streamlit URL shown in the terminal.

## Resume Description

Built a Streamlit-based AI design token generator that extracts dominant image colors using MiniBatch K-Means in LAB color space and generates semantic light-theme CSS variables with palette scoring.

## Interview Explanation

This project uses unsupervised learning for color extraction. The image is resized, converted into RGB pixels, and then transformed into LAB color space because LAB better represents human color perception than raw RGB. MiniBatch K-Means groups similar colors together, and the cluster centers become the dominant colors. The app then uses brightness, saturation, and color scoring logic to assign colors to UI roles such as background, text, primary, accent, surface, muted, and border.

