Sentiment Analysis on Amazon Reviews
Overview
This project performs sentiment analysis on Amazon review data using machine learning models.
The notebook SentimentAnalysis.ipynb contains all code for:
Data preprocessing (cleaning, tokenization, stopword removal, stemming)
Feature extraction (Bag of Words and TF-IDF)
Training multiple ML models: Logistic Regression, Naive Bayes, Decision Tree
Evaluating models using Accuracy, Precision, Recall, and F1 Score
Visualizing class distribution of training data
Dataset
The dataset used is Amazon Reviews Polarity from Kaggle.
train.csv and test.csv are large files (over GitHub limit).
These files are not uploaded to GitHub due to size constraints.
How the Notebook Handles the Dataset
The notebook automatically downloads the dataset from Google Drive using gdown.
Upload the train and test CSVs to your Google Drive.
Get the shareable links and replace in the notebook:
Python
train_url = "https://drive.google.com/uc?id=1Cg20JlgHz6wQYSJC55qs6H5KIUzm15Hv"
test_url  = "https://drive.google.com/uc?id=1lUd0AbkhXtn4MJXq3K_1UPx1eC9zwuHf"
Run all cells in the notebook. The large dataset will be downloaded to the dataset/ folder.
Requirements
Python 3.11 or above
Libraries: pandas, numpy, nltk, scikit-learn, matplotlib, gdown
Install missing libraries using:
Bash
pip install pandas numpy nltk scikit-learn matplotlib gdown
How to Run
Open SentimentAnalysis.ipynb in VS Code or Jupyter Notebook.
Run all cells in order:
Dataset will be downloaded automatically
Preprocessing and model training will execute
Charts and evaluation metrics will appear
Output
Class distribution chart for training data
Accuracy, Precision, Recall, F1 Score for each model
Comparison table of all models
Note: If running with a full dataset, your system may take some time and use high memory. You can test using a small subset first.