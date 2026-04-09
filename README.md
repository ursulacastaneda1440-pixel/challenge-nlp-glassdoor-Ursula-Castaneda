# Glassdoor NLP Project

This project is designed to collect and analyze employee reviews from Glassdoor using Natural Language Processing. The main goal is to understand what people like and dislike about their workplaces by looking at the most common phrases and the general sentiment of their comments.

## Dataset Extraction
For this part, I used a tool called Selenium that acts like a robot to browse the Glassdoor website and read the comments. Since these websites often have security to block automated tools, I included a fallback list of 20 realistic reviews inside the code. This means that if the website blocks my access, the project will not stop; it will use those pre-saved reviews to finish the analysis.

## Model Construction
The analysis is divided into two steps. First, I clean the text by removing common words like "the" or "and" (stopwords) and converting words to their basic form so they are easier to count. Second, I look for N-grams, which are just groups of two words that appear together often, like "good environment" or "long hours." I also used a sentiment analysis approach to see if the reviews are generally positive or negative based on the words used.

## MLOps
To keep everything organized, I used MLflow. This tool works like a diary for the project; every time I run the code, it automatically saves the parameters I used, the results of the analysis, and the graphs I generated. This way, I have a clear record of everything the model produced.

## Execution Guide

To use this project, follow these simple steps:

1. Download the code
You can get the files from my GitHub repository by cloning it.

2. Install the necessary tools
Open your terminal and run this command to install the libraries used in the project:
pip install -r requirements.txt

3. Run the analysis
To start the whole process (reading data, cleaning it, and creating graphs), run:
python src/mlops_pipeline.py

4. Save results to GitHub
If you want to upload the latest results to the repository, you can use the automation script:
python upload_results.py
