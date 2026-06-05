# 🧹 Data Cleaning Challenge 

## 📌 Project Overview
This project demonstrates basic **data cleaning techniques** using Python.  
It includes checking and handling missing values, data type conversion, validation, and visualization.

The dataset used is a small Titanic-style dataset containing:
- PassengerId
- Survived (0 = No, 1 = Yes)

---

## 📂 Dataset
The dataset is a simplified version of Titanic survival data.

You can also explore the original dataset here:  
:contentReference[oaicite:0]{index=0}  
https://www.kaggle.com/c/titanic/data

---

## ⚙️ Features Covered

### ✔ Data Cleaning Steps
- Missing value check
- Data type conversion
- Duplicate detection
- Data validation (binary check for Survived column)

### ✔ Data Analysis
- Summary statistics using `describe()`

### ✔ Data Visualization
- Survival count plot
- PassengerId distribution boxplot

### ✔ Output
- Clean dataset saved as:
```
cleaned_passenger_data.csv
```

---

## 🧰 Technologies Used
- Python 🐍
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

## 🚀 How to Run the Project

### 1️⃣ Install dependencies
```bash
pip install pandas numpy matplotlib seaborn
```

### 2️⃣ Run the script
```bash
python data_cleaning.py
```

---

## 📊 Example Output

- No missing values found
- No duplicate rows
- Clean dataset generated successfully
- Visual graphs for data distribution

---

## 📁 Project Structure
```
Data-Cleaning-Challenge/
│
├── data_cleaning.py
├── cleaned_passenger_data.csv
└── README.md
```

---

## 🎯 Learning Outcome
- Understanding real-world data cleaning workflow
- Handling structured datasets using Pandas
- Performing basic data validation
- Visualizing data using Seaborn and Matplotlib

---

