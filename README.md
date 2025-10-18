# 🌍 GDP Data Analysis Project

This project analyzes world GDP data by **region** and **income group** using Python and pandas.  
It helps understand how GDP varies across different parts of the world and income categories.

---

## 🚀 How to Run the Project

1. **Activate your virtual environment**
.venv\Scripts\activate




2. **Install required libraries**
pip install -r requirements.txt



3. **Run the main script**
python main.py



## 📁 Project Structure

world-gdp-dashboard/
├─ .venv/ # Virtual environment (ignored by Git)
├─ app/ # Dashboard or app files (optional)
├─ scripts/ # Data analysis or cleaning scripts
├─ data/ # Contains dataset (e.g., world_gdp.csv)
├─ requirements.txt # Python dependencies
├─ main.py # Main Python file
├─ .gitignore # Ignored files list
└─ README.md # Project documentation



## 📊 What the Project Does

- Loads GDP dataset (CSV file with `;` separator)
- Groups data by **Region_Name**
- Calculates **average GDP (in millions)** for each region
- Prints a clean summary in the terminal

**Example Output:**
Average GDP by Region:
Region_Name Total_Gdp_Million
0 AFRICA 500.23
1 AMERICAS 3200.87
2 ASIA 4500.12
3 EUROPE 3900.55
4 OCEANIA 950.34



## 🧠 Key Concepts Used

- pandas DataFrame handling  
- Data grouping and aggregation (`groupby`)  
- Calculating mean values  
- Organizing a clean Python project structure  
- Preparing a project for GitHub  

---

## 👩‍💻 Author

**Tooba Aziz**  
Project created to practice **Python**, **pandas**, and **data analysis fundamentals**.