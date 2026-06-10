# StatForge 📊

StatForge is a modular statistics application built from scratch. The core purpose of this project is to master the fundamentals of statistics by manually implementing mathematical formulas and analytical logic in the backend, rather than relying on heavy third-party external libraries.

The app is broken down into distinct modules, allowing users to input datasets, compute key statistical metrics, and generate quick data analyses.

## 🚀 Features & Modules

### 1. Descriptive Statistics
* **Measures of Central Tendency:** Mean, Median, and Mode (including handling uniform/non-modal distributions!).
* **Measures of Dispersion:** Range, Variance ($s^2$ / $\sigma^2$), Standard Deviation ($s$ / $\sigma$), and Mean Absolute Deviation (MAD).
* **Quartiles & Percentiles:** Data distribution breakdowns.

### 2. Probability & Distributions (In Progress)
* Probability mass functions for Binomial and Poisson distributions.
* Z-Score calculation and Normal Distribution mapping.

### 3. Quick Analysis Module
* **Outlier Detection:** Identifying anomalies using the IQR (Interquartile Range) method.
* **Data Summary:** A quick snapshot report of any uploaded or inputted dataset.

---

## 🛠️ Tech Stack & Philosophy

* **Backend & Logic:** Written in pure, native **Python**. To maximize the learning experience, all statistical metrics and formulas are built algorithmically from scratch using custom code rather than relying on external libraries like NumPy or Pandas.
* **Frontend & UI:** Built using **Streamlit**, a Python-based framework that allows for the rapid creation of clean, interactive, and responsive web interfaces directly from Python scripts.

**The "No-Shortcut" Rule:** Every single statistical calculation—from a basic arithmetic mean to complex dispersion metrics—is hand-coded. For example, rather than calling a built-in variance function, the app computes sample variance ($s^2$) by stepping through the mathematical formula manually:

$$s^2 = \frac{\sum (x_i - \bar{x})^2}{n - 1}$$

---

## 📂 Project Structure

```text
├── src/
│   ├── math_engine/       # Pure statistical functions (The Core Math)
│   │   ├── __init__.py    # Makes this folder a Python package
│   │   ├── central.py     # Manual math for Mean, Median, Mode
│   │   └── dispersion.py  # Manual math for Variance, Std Dev, Range
│   │
│   └── modules/           # Streamlit pages / Features
│       ├── descriptive.py # UI for descriptive stats module
│       └── analysis.py    # UI for quick analysis module
│
├── app.py                 # The main entry point for Streamlit
├── requirements.txt       # Replaces package.json (lists Python dependencies)
└── README.md              # Project documentation
