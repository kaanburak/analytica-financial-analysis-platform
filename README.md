# Analytica - Web-Based Financial Analysis Platform

Analytica is a web-based financial analysis platform developed to apply numerical methods to real-world stock market data.  
The project allows users to build a personal stock portfolio and analyze it using computational finance techniques.

This project was developed as part of a Numerical Methods course project and focuses on combining mathematical methods, financial analysis, and web application development.

## Project Overview

The main purpose of Analytica is to bridge the gap between theoretical numerical methods and practical financial applications.  
Instead of only displaying raw stock data, the platform processes financial data and generates meaningful insights such as portfolio risk, return, momentum, volatility, and investment growth simulations.

Users can create a portfolio, send it to the backend for analysis, and view the results through a dynamic web dashboard.

## Features

- Stock portfolio creation
- Real-time stock data fetching with yfinance
- Momentum analysis using numerical differentiation
- Linear and cubic interpolation comparison
- Implied volatility calculation using root finding
- Portfolio optimization using Sharpe ratio maximization
- Target-return portfolio calculation using linear systems
- LU decomposition performance comparison
- Numerical integration of stock price data
- Investment growth simulation using ordinary differential equations
- Dynamic frontend dashboard with charts and result cards

## Numerical Methods Used

The project applies several numerical methods in a financial context:

### Numerical Differentiation
Used to calculate stock momentum by estimating the rate of change of stock prices over time.

### Interpolation
Linear and cubic interpolation methods are used to estimate missing values and compare different curve-fitting approaches.

### Root Finding
Used to calculate implied volatility by solving the Black-Scholes equation in reverse.

### Optimization
Used to find an optimal portfolio allocation by maximizing the Sharpe ratio.

### Linear Systems
Used to calculate portfolio weights for a specific target return.

### LU Decomposition
Used to compare performance between direct solving and LU-based solving for repeated linear system calculations.

### Numerical Integration
Used to calculate the area under the stock price curve as a cumulative value metric.

### Ordinary Differential Equations
Used to simulate long-term investment growth with compound interest and regular contributions.

## Technology Stack

### Backend
- Python
- Flask

### Numerical and Data Processing
- NumPy
- SciPy
- Pandas
- yfinance

### Data Visualization
- Matplotlib

### Frontend
- HTML5
- CSS3
- JavaScript
- Fetch API
- LocalStorage

## Project Structure

```text
Analytica/
├── app.py
├── numerical_methods/
│   ├── differentiation.py
│   ├── interpolation.py
│   ├── root_finding.py
│   ├── optimization.py
│   ├── linear_systems.py
│   ├── integration.py
│   └── ode_solver.py
├── static/
│   ├── app.js
│   ├── profile.js
│   └── style.css
├── templates/
│   ├── index.html
│   └── profile.html
├── requirements.txt
├── README.md
└── .gitignore