# 🖼️ Generative AI Slide Creator

This project takes text input (notes, outlines, or paragraphs) and generates **PowerPoint slides automatically**.  

## 🚀 Features
- Converts text to slides with titles and bullet points
- Optionally adds visuals/icons
- Exports as `.pptx`
- Example notes included


## ⚙️ Installation
```bash
git clone https://github.com/yourusername/ai-slide-creator.git
cd ai-slide-creator
pip install -r requirements.txt
```

## ▶️ Usage
```
python src/pipeline.py --notes data/sample_notes.txt --output assets/sample_presentation.pptx
```

## Output:

Generated presentation saved to assets/sample_presentation.pptx

## 📊 Tech Stack

Python

AI/NLP: Hugging Face / GPT for text summarization / slide creation

Presentation generation: python-pptx

## Requirements  

```txt
python-pptx
transformers
torch
pytest
```

