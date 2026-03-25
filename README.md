# 🏷️ Python Web Price Tracker

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Web Scraping](https://img.shields.io/badge/Web-Scraping-green)
![Automation](https://img.shields.io/badge/Automation-Tool-orange)
![Status](https://img.shields.io/badge/Status-Active-success)

An automated *Python web scraping tool* that monitors product prices on e-commerce websites and sends *instant desktop notifications* when the price drops.  
Perfect for catching discounts and deals automatically without manually checking product pages.

---

# 📖 Project Overview

This project is a *Python automation script* designed to track the price of a product from a given URL.

The script sends an HTTP request to the product page, parses the HTML content, extracts the price, and compares it with a predefined target value. When the price drops below the target threshold, the user receives a *desktop notification*.

To avoid basic anti-bot detection mechanisms, the script includes *custom HTTP headers* such as a User-Agent that simulates a real browser request.

The application runs continuously in a loop and checks the product price at configurable time intervals.

---

# 🚀 Features

✔ *Real-Time Price Monitoring*  
Continuously checks product prices directly from the webpage.

✔ *Web Scraping with BeautifulSoup*  
Parses the HTML structure to locate and extract the price element.

✔ *Data Cleaning & Error Handling*  
Handles currency symbols, spaces, and NoneType errors safely.

✔ *Desktop Notifications*  
Uses the Plyer library to display system notifications when the price drops.

✔ *Custom HTTP Headers*  
Imitates a real browser request to avoid simple anti-bot blocks.

✔ *Automated Background Loop*  
Runs continuously and checks prices at configurable intervals.

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|--------|
| Python 3.12+ | Core programming language |
| Requests | Sending HTTP requests |
| BeautifulSoup4 | HTML parsing and data extraction |
| Plyer | Cross-platform desktop notifications |

---

# ⚙️ Installation

## 1️⃣ Clone the repository

bash
git clone https://github.com/YOUR_USERNAME/python-web-price-tracker.git
cd python-web-price-tracker


## 2️⃣ Install dependencies

bash
pip install -r requirements.txt


---

# ▶️ Usage

1. Open the script:


web_price_tracker.py


2. Configure the following variables:

python
URL_PRODUS = "PRODUCT_URL"
PRET_TARGET = 1000


3. Run the script:

bash
python web_price_tracker.py


The program will start monitoring the product price and notify you if the price drops below the target.

---

# 📂 Project Structure


python-web-price-tracker
│
├── web_price_tracker.py    # Main automation script
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation


---

# 📌 Future Improvements

- Email notifications
- Telegram / Discord alerts
- Support for multiple products
- Price history logging
- Graph visualization of price changes

---

# 👨‍💻 Author

Developed as a *Python automation and web scraping project* for learning and portfolio purposes.