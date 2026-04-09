# Glassdoor NLP Analysis - MLOps Challenge

This project performs Web Scraping on Glassdoor to analyze employee feedback using Natural Language Processing (NLP) and MLOps best practices.

## Project Structure
- `src/preprocessing.py`: Scrapes data and applies Lemmatization/Stopwords.
- `src/model_training.py`: Sentiment analysis using VADER.
- `src/evaluation.py`: Generates N-gram distribution plots.
- `src/mlops_pipeline.py`: Orchestrates the full pipeline with MLflow tracking.

## How to Run
1. Install dependencies: `pip install pandas selenium nltk mlflow matplotlib seaborn`
2. Run the pipeline: `python src/mlops_pipeline.py`
3. View results: `mlflow ui`
