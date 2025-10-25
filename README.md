# Customer Bank Churn Prediction

A machine learning web application that predicts customer churn for banking institutions using XGBoost algorithm. The application is built with Streamlit and provides an interactive interface for real-time churn prediction.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Model Information](#model-information)
- [Input Features](#input-features)
- [Technology Stack](#technology-stack)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This project implements a customer churn prediction system for banks. It uses historical customer data to train an XGBoost model that can predict whether a customer is likely to leave the bank. The web application provides an intuitive interface for bank employees to input customer information and get real-time churn predictions.

## ✨ Features

- **Interactive Web Interface**: User-friendly Streamlit interface
- **Real-time Predictions**: Instant churn probability calculations
- **Multiple Input Parameters**: Supports various customer attributes
- **Probability Scoring**: Provides churn probability percentages
- **Data Preprocessing**: Automatic handling of categorical variables
- **Responsive Design**: Works on different screen sizes

## 📁 Project Structure

```
customer_bank_churn/
│
├── app.py                      # Main Streamlit application
├── churn_predict_model         # Trained XGBoost model (pickle file)
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── Project_Documentation.docx  # Detailed project documentation
│
└── model_files/
    ├── churn_customer.ipynb    # Jupyter notebook for model training
    └── Churn_Modelling.csv     # Dataset used for training
```

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Step-by-Step Installation

1. **Clone or Download the Project**
   ```bash
   # If using git
   git clone <repository-url>
   cd customer_bank_churn
   
   # Or download and extract the project folder
   ```

2. **Navigate to Project Directory**
   ```bash
   cd customer_bank_churn
   ```

3. **Install Required Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Dependencies

The project requires the following Python packages:

- `streamlit>=1.28.0` - Web application framework
- `joblib>=1.3.0` - Model serialization
- `numpy>=1.24.0` - Numerical computations
- `pandas>=2.0.0` - Data manipulation
- `scikit-learn>=1.3.0` - Machine learning utilities
- `xgboost>=1.7.0` - XGBoost algorithm

## 💻 Usage

### Running the Application

1. **Start the Streamlit Server**
   ```bash
   streamlit run app.py
   ```

2. **Access the Application**
   - Open your web browser
   - Navigate to: `http://localhost:8501`
   - The application will load automatically

### Using the Prediction Interface

1. **Input Customer Information**
   - Use the sidebar to enter customer details
   - All fields are required for accurate prediction

2. **View Prediction Results**
   - Churn probability percentage
   - Binary prediction (Churn/No Churn)
   - Input data summary

### Example Usage

```bash
# Navigate to project directory
cd path/to/customer_bank_churn

# Run the application
streamlit run app.py

# Open browser and go to http://localhost:8501
```

## 🤖 Model Information

### Algorithm
- **Model Type**: XGBoost Classifier
- **Training Data**: Historical bank customer data
- **Performance**: Optimized for churn prediction accuracy

### Data Preprocessing
- **Categorical Encoding**: One-hot encoding for Geography and Gender
- **Feature Selection**: Key customer attributes
- **Data Balancing**: Handled class imbalance in training data

### Model Features
The model uses the following features for prediction:
- Customer demographics (Age, Gender, Geography)
- Account information (Credit Score, Balance, Tenure)
- Product usage (Number of Products, Credit Card, Active Member)
- Financial data (Estimated Salary)

## 📊 Input Features

| Feature | Type | Description | Range/Options |
|---------|------|-------------|---------------|
| Credit Score | Numerical | Customer's credit score | 350-850 |
| Geography | Categorical | Customer's country | France, Germany, Spain |
| Gender | Categorical | Customer's gender | Female, Male |
| Age | Numerical | Customer's age | 18-92 years |
| Tenure | Numerical | Years with the bank | 0-10 years |
| Balance | Numerical | Account balance | 0-250,000 |
| Number of Products | Numerical | Bank products used | 1-4 |
| Has Credit Card | Binary | Credit card ownership | 0 (No), 1 (Yes) |
| Is Active Member | Binary | Account activity status | 0 (No), 1 (Yes) |
| Estimated Salary | Numerical | Annual salary estimate | 0-200,000 |

## 🛠️ Technology Stack

### Backend
- **Python 3.13.2** - Core programming language
- **XGBoost** - Machine learning algorithm
- **scikit-learn** - ML utilities and preprocessing
- **pandas** - Data manipulation
- **numpy** - Numerical computations
- **joblib** - Model serialization

### Frontend
- **Streamlit** - Web application framework
- **HTML/CSS** - UI components (handled by Streamlit)

### Development Tools
- **Jupyter Notebook** - Model development and experimentation
- **VS Code** - Code editor (recommended)

## 🔧 Configuration

### Streamlit Configuration
The application uses default Streamlit settings. To customize:

1. Create `.streamlit/config.toml` in your home directory
2. Add custom configurations:
   ```toml
   [browser]
   gatherUsageStats = false
   
   [server]
   port = 8501
   ```

### Model Configuration
- Model file: `churn_predict_model`
- Expected input columns: Pre-defined in the application
- Preprocessing: Automatic one-hot encoding

## 📈 Performance

### Model Metrics
- **Accuracy**: Optimized for banking industry standards
- **Precision**: Minimizes false positive churn predictions
- **Recall**: Identifies actual churning customers effectively

### Application Performance
- **Load Time**: Fast model loading with joblib
- **Response Time**: Near-instant predictions
- **Scalability**: Suitable for single-user or small team usage

## 🐛 Troubleshooting

### Common Issues

1. **Module Not Found Error**
   ```bash
   # Ensure all dependencies are installed
   pip install -r requirements.txt
   ```

2. **Model File Not Found**
   - Ensure `churn_predict_model` file exists in the project directory
   - Check file permissions

3. **Port Already in Use**
   ```bash
   # Use a different port
   streamlit run app.py --server.port 8502
   ```

4. **Browser Not Opening Automatically**
   - Manually navigate to `http://localhost:8501`
   - Check firewall settings

### Getting Help

If you encounter issues:
1. Check the terminal output for error messages
2. Verify all dependencies are correctly installed
3. Ensure Python version compatibility (3.8+)
4. Check that all required files are present

## 📝 Future Enhancements

### Planned Features
- [ ] Model retraining interface
- [ ] Batch prediction capabilities
- [ ] Advanced visualization dashboards
- [ ] Model performance monitoring
- [ ] Export prediction results
- [ ] User authentication
- [ ] Database integration

### Performance Improvements
- [ ] Model optimization
- [ ] Caching mechanisms
- [ ] API endpoint creation
- [ ] Docker containerization

## 🤝 Contributing

We welcome contributions to improve this project:

1. **Fork the Repository**
2. **Create a Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make Changes and Test**
4. **Submit a Pull Request**

### Contribution Guidelines
- Follow Python PEP 8 style guidelines
- Add appropriate documentation
- Include tests for new features
- Update README if necessary

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Contact

For questions, suggestions, or support:
- **Project Repository**: [\[Repo Link\]](https://github.com/smart9988/Customer_Banking_Churn.git)
- **Email**: narasimharaoyeluri151@gmail.com
## 🙏 Acknowledgments

- Dataset source: Banking industry customer data
- XGBoost development team
- Streamlit community
- scikit-learn contributors

---

**Note**: This application is for educational and research purposes. In production environments, ensure proper data privacy compliance and model validation procedures.