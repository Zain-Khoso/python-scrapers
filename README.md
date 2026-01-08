# Python Scrapers

This project is designed to handle large-scale data extraction from multiple sources using [Scrapy](https://www.scrapy.org/).

---

## 📁 Project Structure
`scraper/spiders/`: Contains individual spider files.

`scraper/pipelines.py`: Logic for the Bulk MongoDB insertion.

`scraper/items.py`: Schema definitions for your scraped data.

`scrapy.cfg`: Main configuration file for the Scrapy project.

---

## 🕷️ Spiders

This project is designed to host multiple independent spiders. Each spider is located in `scraper/spiders/` and can be configured with its own unique logic and settings.

### 1. PakMCQs Spider (`pakmcqs.py`)
This is the primary spider currently implemented. It is designed to navigate through the category-based structure of the PakMCQs website.

* **Logic**: It identifies categories from the URL, extracts question text, parses multiple-choice options, and identifies the correct answer by detecting `<strong>` tags within the HTML structure.
* **Data Structure**: Each yielded item contains:
    * `category`: The specific subject or topic.
    * `text`: The actual question being asked.
    * `options`: A cleaned list of all available choices.
    * `answerIndex`: The 0-based index of the correct option.
    * `url`: The source link for data verification.

---

## 🛠️ Installation & Setup

Follow these steps to use these Spiders.

### 1. Clone the Repository
```bash
git clone https://github.com/Zain-Khoso/python-scrapers.git
cd python-scrapers
```

### 2. Set up a Virtual Environment
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Create Environment Variables
```bash
cp .env.example .env
```
*Note: Create a `.env` file manually and copy the `.env.example` file's content there if on windows.*

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## ⚠️ Educational & Prototyping Disclaimer

**Please Note:** This project is built strictly for **educational and prototyping purposes**. 

---

Made with Problem Solving by [Zain Khoso](https://linkedin.com/in/zain-khoso).