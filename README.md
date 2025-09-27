# SymptomED Matcher 🏥

A Django-powered AI symptom checker that matches user symptoms to potential diseases using machine learning, providing comprehensive medical guidance including treatments, medications, and home remedies.

## 🎯 Overview

SymptomED Matcher is an intelligent web application that leverages machine learning to help users identify potential diseases based on their symptoms. Built with Django and scikit-learn, it provides a user-friendly interface for symptom input and returns detailed medical information including treatment options, recommended medications, and home remedies.

## ✨ Features

- **Intelligent Symptom Matching**: Uses Random Forest classification with multi-output capabilities
- **Comprehensive Medical Database**: Extensive symptom-disease mapping with treatment information
- **Multi-Modal Predictions**: Supports multiple simultaneous symptom inputs
- **Treatment Recommendations**: Provides medications, treatments, and home remedies
- **Responsive Web Interface**: Clean, intuitive Django-powered frontend
- **Real-time Processing**: Instant symptom analysis and disease prediction

## 🛠 Technical Stack

- **Backend**: Django 5.0.2
- **Machine Learning**: scikit-learn 1.4.2, pandas 2.2.2, numpy 1.26.4
- **Model**: Random Forest Classifier with MultiOutputClassifier
- **Database**: SQLite (development), PostgreSQL-ready
- **Data Processing**: MultiLabelBinarizer for symptom encoding
- **Model Persistence**: joblib for model serialization

## 📊 Machine Learning Architecture

The application employs a sophisticated ML pipeline:

1. **Data Preprocessing** (`preprocess.py`):

   - CSV data loading and cleaning
   - Multi-label binarization for symptom encoding
   - Train-test split with stratification

2. **Model Training** (`machine_learning_symptom_checker.py`):

   - Random Forest with 100 estimators
   - Multi-output classification for disease prediction
   - Model persistence with joblib

3. **Prediction Engine** (`views.py`):
   - Real-time symptom processing
   - Disease matching and ranking
   - Treatment recommendation retrieval

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Django 5.0+
- scikit-learn
- pandas
- numpy

### Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd MachineLearning
   ```

2. **Set up virtual environment**

   ```bash
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install django scikit-learn pandas numpy joblib
   ```

4. **Navigate to project directory**

   ```bash
   cd myproject
   ```

5. **Run migrations**

   ```bash
   python manage.py migrate
   ```

6. **Start development server**

   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Open http://127.0.0.1:8000/ in your browser

## 📁 Project Structure

```
MachineLearning/
├── env/                          # Virtual environment
└── myproject/                    # Django project root
    ├── manage.py                 # Django management script
    ├── myproject/                # Project configuration
    │   ├── settings.py           # Django settings
    │   ├── urls.py              # URL routing
    │   ├── wsgi.py              # WSGI configuration
    │   └── asgi.py              # ASGI configuration
    └── symptomedmatcher/         # Main application
        ├── machine_learning_symptom_checker.py  # ML model training
        ├── preprocess.py         # Data preprocessing utilities
        ├── views.py             # Django views and prediction logic
        ├── models.py            # Django models
        ├── urls.py              # App URL patterns
        ├── forms.py             # Django forms
        ├── symptoms.csv         # Medical database
        └── templates/           # HTML templates
            └── symptomedmatcher/
                ├── form.html    # Symptom input form
                └── about.html   # About page
```

## 🔬 Data Schema

The medical database (`symptoms.csv`) contains:

| Column          | Description           | Example                                      |
| --------------- | --------------------- | -------------------------------------------- |
| `symptom`       | Patient symptom       | "Headache"                                   |
| `disease`       | Associated disease    | "Migraine"                                   |
| `treatment`     | Recommended treatment | "Rest"                                       |
| `medicine`      | Suggested medication  | "Acetaminophen"                              |
| `home_remedies` | Natural remedies      | "Apply cold compress, Drink plenty of water" |

## 🎮 Usage

1. **Access the Symptom Checker**

   - Navigate to the home page
   - Enter symptoms separated by commas (e.g., "headache, fever, fatigue")

2. **View Results**

   - Receive matched diseases with confidence scores
   - Get treatment recommendations
   - Review suggested medications and home remedies

3. **Additional Information**
   - Visit the About page for application details
   - Learn about the ML methodology and data sources

## 🧠 Machine Learning Details

### Model Specifications

- **Algorithm**: Random Forest Classifier
- **Configuration**: 100 estimators, random_state=42
- **Architecture**: MultiOutputClassifier for multi-label prediction
- **Encoding**: MultiLabelBinarizer for symptom vectorization
- **Training Split**: 80/20 train-test split

### Performance Features

- Handles multiple simultaneous symptoms
- Provides probabilistic disease predictions
- Supports incremental model updates
- Efficient real-time inference

## 🔧 Configuration

### Django Settings

Key configurations in `settings.py`:

- Development mode enabled (`DEBUG = True`)
- SQLite database for development
- Static files configuration
- Security settings for production deployment

### Model Parameters

Customizable in `machine_learning_symptom_checker.py`:

- Number of estimators
- Random state
- Test split ratio
- Cross-validation parameters

## 🌐 API Endpoints

| Endpoint  | Method   | Description                    |
| --------- | -------- | ------------------------------ |
| `/`       | GET/POST | Main symptom checker interface |
| `/about/` | GET      | Application information page   |
| `/admin/` | GET      | Django admin interface         |

## 🧪 Development

### Adding New Symptoms

1. Update `symptoms.csv` with new entries
2. Retrain the model using `machine_learning_symptom_checker.py`
3. Update model file in the application directory

### Extending the Model

1. Modify preprocessing logic in `preprocess.py`
2. Adjust model parameters in the training script
3. Update prediction logic in `views.py`

## 📋 Dependencies

Core packages and versions:

- Django 5.0.2 - Web framework
- scikit-learn 1.4.2 - Machine learning
- pandas 2.2.2 - Data manipulation
- numpy 1.26.4 - Numerical computing
- joblib 1.4.2 - Model persistence

## ⚠️ Disclaimer

**Medical Disclaimer**: This application is for educational and informational purposes only. It is not intended to be a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of qualified healthcare providers with any questions regarding medical conditions.

## 🔮 Future Enhancements

- **Advanced ML Models**: Integration of deep learning architectures
- **Symptom Severity**: Weighted symptom importance
- **User Profiles**: Personalized medical history tracking
- **API Development**: RESTful API for mobile applications
- **Real-time Updates**: Dynamic model retraining
- **Multilingual Support**: International symptom databases
- **Integration**: Electronic Health Record (EHR) compatibility
