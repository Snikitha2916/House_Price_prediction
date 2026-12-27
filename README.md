# 🏡 Home Lens – Smart House Price Prediction

**Discover Homes. Know Their Value.**

Home Lens is a Machine Learning-based web application designed to estimate house prices based on property details such as area, number of bedrooms, bathrooms, property age, and parking spaces.

The application provides an interactive and user-friendly interface with property exploration, price prediction, property comparison, market insights, and EMI calculation features.

## ✨ Features

- 🏠 **Home Dashboard** – Attractive landing page with an overview of the application.
- 🔎 **Explore Properties** – Browse sample properties and view their estimated prices.
- 🧮 **Price Prediction** – Predict house prices using Machine Learning based on property details.
- ⚖️ **Compare Properties** – Compare two properties based on their estimated prices and specifications.
- 📊 **Market Insights** – Visualize property price distributions and dataset trends using interactive charts.
- ❤️ **Favourites** – Save and manage favourite properties during your session.
- 💰 **EMI Calculator** – Calculate monthly home loan payments based on loan amount, interest rate, and repayment period.
- 📄 **PDF Report** – Download a PDF report containing property details and predicted price.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application development |
| Pandas | Data handling and processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning model |
| Joblib | Model saving and loading |
| Plotly | Interactive data visualization |
| ReportLab | PDF report generation |
| HTML & CSS | Interface styling |

## 🤖 Machine Learning Model

Home Lens uses a **Linear Regression** model to estimate property prices.

### Input Features
- Area (square feet)
- Number of bedrooms
- Number of bathrooms
- Property age
- Number of parking spaces

### Output
- Estimated house price in Lakhs.

The model is trained using a generated sample dataset. Therefore, predictions are experimental estimates and should not be considered actual real-estate market valuations.

## 📁 Project Structure

```text
HomePrice/
│
├── app.py
├── train_model.py
├── model.pkl
