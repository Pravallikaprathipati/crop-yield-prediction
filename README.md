# Crop Yield Prediction – Agent Workflow

## Overview
This project implements a crop yield prediction system using a machine learning model.
The focus of the solution is on clear workflow design, reasoning, and orchestration from input to output.

## Agent Workflow
The system follows a simple and structured agent flow:

1. The user provides input parameters such as area, crop type, and year.
2. The backend agent receives the input through an API request.
3. The input data is processed by encoding categorical values and applying feature scaling.
4. The processed input is passed to a trained machine learning model.
5. The model generates a crop yield prediction.
6. The prediction is returned to the user as a JSON response.

This workflow demonstrates clear reasoning and planning from data ingestion to inference.

## Reasoning and Planning Logic
- Relevant features are selected from historical agricultural data.
- Categorical inputs are handled internally to maintain a simple user interface.
- The model is evaluated using standard regression metrics to ensure reliable predictions.
- The system is designed to separate training logic and inference logic for clarity.

## Technology Stack
- Python
- Pandas and NumPy
- Scikit-learn
- FastAPI

## Sample Input
```json
{
  "area": "India",
  "item": "Rice",
  "year": 2020
}


##Sample Output
{
  "predicted_yield": 270534.26
}
