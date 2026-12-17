# SMS Spam Classifier

Building a ML model to classify SMS b/w spam and not spam.

## Dataset Used

**Name and Source :-** [SMS Spam Collection Dataset(Kaggle)](https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset).

**Details :-** The dataset contains 5572 rows and mainly 2 important columns used for training and testing.There are 3other columns which are of no use are dropped.

## Model Performance Summary Table

Here i trained 6 models on 2 different types of Vectorization technique and 3 different Naive Bayes Algorithm.

| Vectorization| Naive Bayes| Accuracy | Spam (Class 1) Precision | Spam (Class 1) Recall | Spam (Class 1) F1-Score |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **CountVectorizer** | **MultinomialNB** | **98.39%** | **0.99** | **0.89** | **0.94** |
| **CountVectorizer** | BernoulliNB | 97.49% | 1.00 | 0.81 | 0.90 |
| **CountVectorizer** | GaussianNB | 90.04% | 0.58 | 0.92 | 0.71 |
| **TfidfVectorizer** | BernoulliNB | 97.49% | 1.00 | 0.81 | 0.90 |
| **TfidfVectorizer** | MultinomialNB | 96.23% | 1.00 | 0.72 | 0.84 |
| **TfidfVectorizer** | GaussianNB | 89.69% | 0.57 | 0.90 | 0.70 |

For this SMS classification task the combination of CountVectorizer	, MultinomialNB is perfectly so we will go with this.

[Check the Notebook Code](./spamClassifier_NaiveBayse.ipynb)

## Tested Live examples on (.pkl file)

```
Message: 'Hey! Are we still meeting for lunch today at 1 PM?'
Prediction: Ham
--------------------------------------------------
Message: 'URGENT! Your mobile number has been awarded a £2,000 prize. Call 09061701461 to claim your reward now!'
Prediction: Spam
--------------------------------------------------
```

## Let's try Logistic Regression

### Logistic Regression Performance Summary
As this is a classification problem lets try Logistic Regression over here to compare Naive Bayes with logistic regression. But as expected Naive Bayes is working slightly better but its a really small difference.

| Vectorization Technique | Model | Accuracy | Class 0 (Ham) F1-Score | Class 1 (Spam) F1-Score |
| :--- | :--- | :---: | :---: | :---: |
| **CountVectorizer** | Logistic Regression | **97.76%** | 0.99 | 0.91 |
| **TfidfVectorizer** | Logistic Regression | **96.77%** | 0.98 | 0.86 |

### Build a Django based Monolithic Website to serve Model

![Banner Psot](django_webAPP/assets/img1.png)

It applies text preprocessing like Removing White Space and then Vectorize the given text using WoB and serve the output from the `.pkl` file. 