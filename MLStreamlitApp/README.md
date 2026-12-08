
# Starbucks Nutrition Machine Learning App

## 1. Project Overview

The Starbucks Nutrition Machine Learning App is an interactive application built using Python and Streamlit. It allows users to explore Starbucks drink nutritional information and use machine learning to predict nutritional values.

The purpose of this project is to demonstrate how machine learning can identify relationships between nutritional variables, such as  calories, carb, fat, fiber, and protein. The application provides users with an accessible way to explore data, customize predictive models, and evaluate their performance without requiring prior programming experience.

Users can:
- Explore the Starbucks nutrition dataset.
- Upload their own CSV file or use the Starbucks sample dataset.
- Choose which numerical variable they want to predict.
- Select between two machine learning models.
- Adjust model hyperparameters.
- Train and test their selected model.
- Evaluate model performance using R² Score and Mean Absolute Error.
- View a graph comparing actual and predicted values.

## 2. Dataset Source
The Starbucks nutrition dataset was obtained from Kaggle and contains nutritional information for a variety of Starbucks beverages.

The dataset includes nutritional variables such as calories, carb, fat, fiber, and protein. These variables allow users to explore relationships between nutritional characteristics and select a numerical target variable for prediction.

Users can explore the provided sample dataset or upload their own CSV file to perform a customized machine learning analysis.


**Dataset:** [Starbucks Nutrition Dataset on Kaggle](https://www.kaggle.com/datasets/utkarshx27/starbucks-nutrition))

## 3. Deployed Application

**Streamlit App:** (https://malshyti-data-science-portfolio-fall2026-9x7ve3nff9bidbkohkxzu.streamlit.app/) 

## 4. Running the App Locally

Follow these steps to run the application on your computer.

### Step 1: Clone the GitHub repository

"git clone YOUR-GITHUB-REPOSITORY-LINK"

### Step 2: Navigate to the project folder

"cd MALSHYTI-Data-Science-Portfolio-Fall2026/MLStreamlitApp"

### Step 3: Install the required libraries

"pip install pipreqs", then run the command "pipreqs"

### Step 4: Run the Streamlit application

"streamlit run app.py"


The application will open in your web browser.

**Note:** Make sure the `starbucks.csv` sample dataset is saved in the MLStreamlitApp folder.

## 5. Required Libraries

| Library | Purpose |
|---|---|
| pandas | Loading and organizing datasets |
| streamlit | Creating the interactive application |
| matplotlib | Creating data visualizations |
| scikit-learn | Building and evaluating machine learning models |

The required library versions are listed in `requirements.txt`.

## 6. Machine Learning Models

The application uses two supervised machine learning regression models.

### Linear Regression

Linear Regression predicts numerical values by identifying relationships between input variables and the selected target variable.

**Adjustable hyperparameter:**
- `fit_intercept`: Allows users to choose whether the model includes an intercept.

### K-Nearest Neighbors Regression

K-Nearest Neighbors Regression predicts numerical values based on similar observations in the dataset.

**Adjustable hyperparameter:**
- `n_neighbors`: Allows users to select how many neighboring observations the model uses to make predictions.

Users can adjust these hyperparameters in the application before training their model.

## 7. Model Evaluation

The application evaluates model performance using two metrics.

### R² Score

Measures how well the model explains variation in the target variable. A score closer to 1 generally indicates a better fit.

### Mean Absolute Error (MAE)

Measures the average difference between predicted and actual values. Lower values indicate more accurate predictions.

### Actual vs. Predicted Values

The application also displays a scatterplot comparing actual values with predicted values to help users visualize model performance.

## 8. Limitations and Future Improvements 

Although the application provides an interactive introduction to predictive machine learning, there are limitations that should be considered: 

1. Model performance depends on the quality and size of the selected dataset.
2. Missing values and outliers may affect prediction accuracy.
3. Linear Regression may not capture complex, nonlinear relationships between nutritional variables.
4. K-Nearest Neighbors Regression can be sensitive to feature scaling. 

Future improvements could include additional machine learning models, expanded data visualizations, and feature scaling


## 9. References

1. [Kaggle](https://www.kaggle.com/) – Source of the Starbucks nutrition dataset used in this project.
2. [Streamlit Documentation](https://docs.streamlit.io/) – Used as a reference for building the interactive application.
3. [Scikit-learn Documentation](https://scikit-learn.org/stable/) – Used as a reference for implementing machine learning models and evaluating model performance.
4. [Pandas Documentation](https://pandas.pydata.org/docs/) – Used as a reference for loading, cleaning, and organizing the dataset.



