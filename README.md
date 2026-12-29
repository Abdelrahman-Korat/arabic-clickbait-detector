# Arabic Clickbait Detector
![Arabic Clickbait Detector Showcase](Arabic%20Clickbait%20Detector%20Poster.png)

A machine learning project that classifies Arabic YouTube video titles as Clickbait or Normal.

I built this project to explore how machine learning can be used to identify clickbait patterns in Arabic titles. The work covers the main steps of a typical ML project: collecting data, preparing labels, training and comparing models, evaluating the final model, and building a small web application to try it out.

## What the Project Does

The user enters an Arabic title, and the application returns:

- The predicted class: Clickbait or Normal.
- The estimated probability of Clickbait.
- A confidence level based on the prediction probability.

The model focuses on patterns in the title itself. It does not analyze the video content or verify whether the information in a title is true. The confidence level is a simple probability-based indicator, not a calibrated measure of certainty.

## Dataset

I collected 4,000 Arabic YouTube video titles using the YouTube Data API.

After cleaning the data and removing duplicate and non-Arabic titles, 3,630 titles remained.

The dataset covers ten categories:

News, Sports, Technology, Gaming, Cooking, Entertainment, Education, Vlogs, Health, and Movies.

### Labeling

I used an AI-assisted approach to label the titles. Each title was assigned one of three labels:

- Clickbait
- Normal
- Uncertain

The final distribution was:

| Label | Number of Titles |
|---|---:|
| Normal | 2,916 |
| Clickbait | 639 |
| Uncertain | 75 |
| **Total** | **3,630** |

Uncertain titles were excluded from model training and evaluation.

The labels were generated with an AI model and were not independently reviewed by human annotators. This is an important limitation of the dataset and should be considered when interpreting the results.

## Model Development

I experimented with three text representation approaches:

- Character-level TF-IDF
- Word-level TF-IDF
- Combined Character and Word TF-IDF

Character-level TF-IDF gave the best cross-validation results, so I selected it for the final model.

The final pipeline uses:

- Character-level TF-IDF
- Logistic Regression
- Balanced class weights

I also used GridSearchCV with 5-fold stratified cross-validation to compare hyperparameter settings.

The selected configuration was:

| Parameter | Value |
|---|---|
| ngram_range | (2, 5) |
| min_df | 2 |
| C | 1.0 |

The decision threshold was selected using out-of-fold predictions on the training data.

## Evaluation

The data was split into training, validation, and test sets using stratified sampling.

| Split | Samples |
|---|---:|
| Training | 2,488 |
| Validation | 533 |
| Test | 534 |

The final model was trained using the training and validation sets, then evaluated on the held-out test set.

### Test Results

| Metric | Score |
|---|---:|
| Accuracy | 85.02% |
| Clickbait Precision | 56.35% |
| Clickbait Recall | 73.96% |
| Clickbait F1-score | 63.96% |
| Average Precision | 73.14% |

### Confusion Matrix

| Actual / Predicted | Normal | Clickbait |
|---|---:|---:|
| Normal | 383 | 55 |
| Clickbait | 25 | 71 |

The model correctly identified 71 of the 96 Clickbait titles in the test set. It also classified 55 Normal titles as Clickbait.

These results show that the model can identify a useful portion of clickbait titles, but its predictions are not always correct. In particular, precision can be improved.

## Try the Application

The project includes a simple web interface built with Gradio.

To run it, first install the dependencies:

```bash
pip install -r requirements.txt
```

Then run:

```bash
python app.py
```

Make sure the trained model and the prediction script are in the expected project locations before launching the application.

## Project Structure

```text
arabic-clickbait-detector/
│
├── data/
│   ├── raw_dataset.csv
│   ├── clean_dataset.csv
│   ├── labeled_dataset.csv
│   ├── labeled_dataset_checkpoint.csv
│   └── splits/
│       ├── train.csv
│       ├── validation.csv
│       └── test.csv
│
├── models/
│   ├── arabic_clickbait_detector.pkl
│   ├── combined_experiments_results.csv
│   ├── decision_threshold.json
│   ├── final_evaluation.json
│   ├── hyperparameter_tuning_results.csv
│   └── test_predictions.csv
│
├── notebooks/
│   ├── 00_setup.ipynb
│   ├── 01_collect_data.ipynb
│   ├── 02_label_data.ipynb
│   └── 03_model_training_and_evaluation.ipynb
│
├── app.py
├── predict.py
├── labeling_guide.md
├── requirements.txt
├── .gitignore
└── README.md## Limitations

There are a few things to keep in mind:

- The labels were generated with AI and were not verified by human annotators.
- The dataset is relatively small and may not cover all Arabic dialects and writing styles.
- Some titles require context that cannot be understood from the title alone.
- The test results measure agreement with the generated labels, not necessarily agreement with human judgments.
- Performance on completely unseen YouTube channels has not been tested separately.

For these reasons, I consider this an experimental project rather than a production-ready detection system.

## Possible Improvements

Some directions I would like to explore next:

- Collecting a larger and more diverse Arabic dataset.
- Reviewing a sample of the labels manually.
- Testing Arabic transformer-based models.
- Evaluating performance on titles from channels not seen during training.
- Improving precision while maintaining useful recall.

## Tools and Libraries

- Python
- Pandas and NumPy
- Scikit-learn
- TF-IDF
- Logistic Regression
- Matplotlib and Seaborn
- Google Colab
- YouTube Data API
- Gradio
