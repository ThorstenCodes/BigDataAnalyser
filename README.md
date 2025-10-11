# 📊 Interactive Data Analyser App

An interactive Streamlit app for simple generation of vizualisations from **CSV/XLSX data files with bar plots, dot plots, and stacked bar plots.
You can use it directly online as a **streamlit app** (see the live demo link)  
—or run it **locally** on your computer or with **Docker**. 

**Note** that data at the moment should  to start with the header line (column names) and that it needs to be in the long f**Note:**  
- Your data file must include a **header row** with column names.  
- The data should be in **long format**, meaning each row represents **one observation**.  
  - Example columns: `Sample`, `Treatment`, `Value`  
  - Example:

| Sample | Treatment | Value |
|--------|-----------|-------|
| A      | Control   | 5.2   |
| B      | Control   | 4.8   |
| A      | Drug      | 6.1   |
| B      | Drug      | 5.9   |

This format ensures the app can correctly group and visualize your data in bar plots, dot plots, and stacked bar plots.


---

## 🧩 Features

- Upload `.csv` or `.xlsx` files.
- Choose X-axis, Y-axis, and optional grouping column.
- Interactive **Altair plots**:
  - Bar plots with error bars and overlaid points.
  - Dot plots with variable size, color, and shape.
  - Normalized stacked bar plots.
- Adjustable dot size and opacity.
- Supports both **quantitative** and **categorical** groupings.

---

## 🚀 Live Demo

Open the app in your browser with **Streamlit Cloud**:  
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge.svg)](https://data-analysis-app-for-everyone.streamlit.app/)

---

## 🛠️ Run Locally

1. Clone the repository:

```
git clone https://github.com/ThorstenCodes/data-analysis-app.git
cd data-analysis-app
```

2. Make sure you are using Python 3.11+

Option 1: Using pyenv
```
# Check if pyenv is installed
pyenv --version

# Install Python 3.11 (or newer)
pyenv install 3.11.9

# Set the Python version locally for your working directory
pyenv local 3.11.9

```

Option 2: Using Conda

```
# Create a new conda environment
conda create -n data_analyser python=3.11

# Activate the environment
conda activate data_analyser
```


3. Install dependencies:

```
pip install -r requirements.txt
```

4. Run the app

```
streamlit run DataAnalyser.py
```

The app will open in your default browser at http://localhost:8501.

## 🐳 Run with Docker

If you prefer to use Docker:

1. Build the Docker image

```
docker build -t data-analyser-app .
```

2. Run the container

```
docker run -p 8501:8501 data-analyser-app
```

Then open http://localhost:8501



⚡ Notes

Use a group column for stacked bars or dot plot encodings. If the group column is quantitative, dot plot points scale with size and color. If categorical, dots are colored and shaped differently.

Supported file formats: .csv and .xlsx.

Tested with Python 3.13 (pyenv) and Streamlit 1.28+.

🧾 License

Licensed under the MIT License.

📬 Contributing

Feel free to open issues or pull requests if you want to suggest improvements or add features!

