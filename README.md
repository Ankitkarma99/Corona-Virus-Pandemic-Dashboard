# **COVID-19 Statewise Dashboard (Dash + Plotly)**

[![Python](https://img.shields.io/badge/Python-3.10-blue)]()
[![Dash](https://img.shields.io/badge/Dash-Framework-black)]()
[![Plotly](https://img.shields.io/badge/Plotly-Graphs-orange)]()
[![Pandas](https://img.shields.io/badge/Pandas-Data_Processing-blue)]()
[![Bootstrap](https://img.shields.io/badge/Bootstrap-UI-blueviolet)]()
[![License](https://img.shields.io/badge/License-MIT-green)]()

---

## 📌 **Project Overview**

This project is a fully interactive **COVID-19 State-wise Dashboard** built using:

* **Dash (Plotly)**
* **Interactive Charts (Bar, Line, Pie)**
* **Bootstrap UI Cards**
* **Dynamic Dropdown-based filtering**
* **Live statistics: Total, Active, Recovered, Deceased**

Users can visually analyze COVID data state-wise and filter by multiple conditions like:
✔️ Case Type
✔️ Commodities (Mask, Sanitizer, Oxygen)
✔️ Zone Types (Red, Blue, Green, Orange)

---

## 📊 **Key Features**

### 🔹 **Summary Cards**

Shows:

* Total cases
* Active cases
* Recovered
* Deaths

With Bootstrap styled cards.

---

### 🔹 **Interactive Graphs**

#### **1️⃣ Bar Plot – Statewise Counts**

Filter by:

* All
* Hospitalized
* Recovered
* Deceased

#### **2️⃣ Line Chart – Commodities Trend**

Shows usage of:

* Masks
* Sanitizer
* Oxygen

#### **3️⃣ Pie Chart – Zone Wise Distribution**

Displays:

* Red Zone
* Green Zone
* Blue Zone
* Orange Zone

---

## 🗂 **Project Structure**

```
📦 Covid-Dashboard
│
├── app.py                          # Dash App
├── state_wise_daily data file IHHPET.csv
├── requirements.txt
└── README.md
```

---

## 🧰 **Tech Stack**

| Technology      | Purpose                     |
| --------------- | --------------------------- |
| **Dash**        | Web app framework           |
| **Plotly**      | Graphs & visualization      |
| **Bootstrap 5** | UI styling                  |
| **Pandas**      | Data reading + manipulation |
| **CSV Dataset** | COVID statewise data        |

---

## 📥 **Installation**

### **1️⃣ Install Dependencies**

```
pip install dash plotly pandas
```

### **2️⃣ Run the Dashboard**

```
python app.py
```

Dashboard will open at:

```
http://127.0.0.1:8050/
```

---

## 📄 **Dataset Used**

File: **state_wise_daily data file IHHPET.csv**

Contains:

* State names
* Confirmed / Recovered / Deceased data
* Mask / Sanitizer / Oxygen usage
* Zone classifications

---

## 📸 **Screenshots (optional)**

You can add:

* Summary Cards View
* Bar + Line Chart
* Pie Chart

---

## 📜 **License**

MIT License.

---
