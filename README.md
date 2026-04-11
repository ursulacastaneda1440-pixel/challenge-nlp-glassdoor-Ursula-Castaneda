# Glassdoor NLP Project

This project is designed to collect and analyze employee reviews from Glassdoor using Natural Language Processing. The main goal is to go beyond the surface and understand what people genuinely like and dislike about their workplaces by analyzing the most common phrases and the overall sentiment of their comments.

## Dataset Extraction
For the data collection phase, I used a tool called Selenium that acts like an automated browser to navigate Glassdoor and read the reviews. However, since websites like Glassdoor frequently block automated tools, I built a robust fallback mechanism into the code. If the scraper gets blocked or cannot find enough reviews, the project automatically switches to a backup dataset downloaded from Kaggle (glassdoor_kaggle.csv). The code is designed to handle different text encodings and map the correct columns on its own, ensuring the pipeline never stops unexpectedly.

## Model Construction
The analysis is broken down into a few logical steps to make sense of the raw text:
First, I clean the text by filtering out common "filler" words like "the" or "and" (known as stopwords) and converting words to their root form. This ensures that words like "working" and "worked" are treated as the same concept. The cleaned data is saved as a new file (comentarios_limpios.csv).
Next, I look for N-grams, which is a technical way of identifying phrases that appear together frequently, such as "great environment" or "long hours." I also apply a sentiment analysis model to score whether the reviews are generally positive or negative. Finally, the script automatically generates a bar chart (ngramas_plot.png) to help visualize the most frequent topics at a glance.

## MLOps
To keep everything organized and reproducible, I integrated MLflow. You can think of it as an automated diary for the project. Every time I run the code, MLflow quietly records the parameters I used, the final sentiment scores, and the generated graphs. This guarantees that I always have a clear, historical record of what the model produced.

## Execution Guide

To run this project on your own machine, follow these steps:

1. Download the code
You can get all the files by cloning this repository to your local computer.

2. Install the necessary tools
Open your terminal and run this command to install all the required Python libraries:
```bash 
pip install -r requirements.txt
