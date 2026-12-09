# Python ML Student Grade Predictor

## Overview
Python ML Student Grade Predictor is a lightweight, dependency-free machine learning project built from scratch in Python. This application implements Ordinary Least Squares (OLS) linear regression to model the mathematical relationship between daily study hours and student exam performance. Designed for clarity and educational transparency, it demonstrates how core predictive algorithms work under the hood without relying on external black-box libraries.

## Features
- **Pure Python Linear Regression:** Computes exact slope and y-intercept parameters using analytical mean squared error (MSE) minimization.
- **Zero External Dependencies:** Runs natively on standard Python 3 installations without requiring NumPy, Pandas, or Scikit-Learn.
- **Fast & Modular Architecture:** Separates model training and inference logic into clean, reusable functions for easy experimentation.
- **Customizable Predictions:** Easily adjust training datasets or target study hours to evaluate different academic scenarios and performance trends.

## Prerequisites
- Python 3.7 or higher installed on your machine
- Basic familiarity with running scripts via a terminal or command prompt

## Installation
1. Clone this repository to your local machine:
   ```bash
   git clone https://github.com
   ```
2. Navigate into the project directory:
   ```bash
   cd python-ml-grade-predictor
   ```

## Usage
Execute the Python prediction script directly from your terminal:
```bash
python3 grade_predictor.py
```

The script will train the linear regression model on the sample dataset and output the predicted exam score percentage for the configured target study hours.

## License
This project is licensed under the MIT License. See the `LICENSE` file for full details.
