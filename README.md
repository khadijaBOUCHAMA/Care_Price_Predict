# Car Price Predictor

A web application that predicts the selling price of a car based on its characteristics.

## 🎯 Features

- **Automatic Prediction**: Estimate a car's price instantly
- **Intuitive Interface**: Simple and user-friendly form
- **Dynamic Loading**: Car models load automatically based on selected brand
- **Multi-Brand Support**: Data for numerous car brands and models

## 📊 Input Features

The application considers the following parameters to predict the price:

- **Car Brand** (company)
- **Car Model** (name)
- **Year of Purchase** (year)
- **Fuel Type** (fuel_type: petrol, diesel, CNG, etc.)
- **Mileage** (kms_driven)

## 🏗️ Architecture

### Backend

- **Framework**: Flask
- **ML Model**: Linear Regression
- **Serialization**: Pickle

### Frontend

- **Framework**: HTML5, CSS3, JavaScript
- **UI Library**: Bootstrap 4.5
- **jQuery**: For AJAX requests

## 📁 Project Structure

```
Care_Price_Predict/
├── application.py              # Main Flask application
├── requirements.txt            # Python dependencies
├── LinearRegressionModel.pkl   # Trained ML model
├── Cleaned_Care.csv           # Car data dataset
├── quikr_car.csv             # Raw data source
├── templates/
│   └── index.html            # User interface
└── static/
    ├── css/
    │   └── style.css         # Custom styles
    └── images/               # Project images
```

## 🚀 Quick Start

### Prerequisites

- Python 3.6+
- pip (Python package manager)

### Installation

1. **Clone the repository** (if applicable)

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Run the application**:
```bash
python application.py
```

4. **Access the application**:
Open your browser and navigate to `http://localhost:5000`

## 📦 Main Dependencies

- **Flask** (1.1.2): Web framework
- **Flask-Cors** (3.0.8): CORS support
- **pandas** (1.0.4): Data manipulation
- **numpy** (1.18.5): Numerical computations
- **scikit-learn** (0.22.2): Machine Learning
- **gunicorn** (20.0.4): WSGI server for production

## 💡 Usage

1. Select the car **brand**
2. The **model** updates automatically based on selected brand
3. Fill in other details (year, fuel type, mileage)
4. Click **"Predict Price"**
5. The estimated price appears in the "Prediction" section

## 🤖 Machine Learning Model

- **Type**: Linear Regression
- **File**: `LinearRegressionModel.pkl`
- **Training Data**: `Cleaned_Care.csv`
- **Output Variable**: Estimated price in dollars

## 🔧 Extension Points

- **Improve Accuracy**: Use advanced models (Random Forest, XGBoost)
- **Add Features**: Color, transmission type, number of owners
- **Deployment**: Prepare for Heroku, AWS, or other cloud platforms
- **Database Integration**: Add database for prediction history

## ⚠️ Development Notes

- The model is loaded at application startup
- Data is read from CSV on each launch
- CORS is enabled for cross-origin requests
- Predictions return values in dollars with 2 decimal places

## 📝 License

This project is provided for informational purposes.

## 👤 Author

Developed as a Machine Learning demonstration project.

---

**Need help?** Refer to the data sources or retrain the model with your own data using scikit-learn.
