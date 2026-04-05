# LPG Price Tracker & Visualizer
This Python project scrapes the latest LPG (Liquefied Petroleum Gas) prices for various Indian cities from FinancialExpress website and generates a visual trend comparison between domestic and commercial rates.

---

## Features

* **Web Scraping:** Utilizes `BeautifulSoup4` to extract real-time pricing tables from the web.
* **Data Cleaning:** `ExtractNumbers` module to strip currency symbols and formatting, converting raw text into processable numerical data.
* **Data Visualization:** Plots domestic vs. commercial LPG prices across different cities using `matplotlib` for easy comparison.

---

## Prerequisites

Before running the script, ensure you have the following installed:

* **Python 3.x**
* **Required Libraries:**
    ```bash
    pip install requests beautifulsoup4 matplotlib extract-numbers
    ```

---

## ## Project Structure

* `fuel_price.py`: The core script that orchestrates fetching, parsing, and plotting the data.

---

## How It Works

### 1. Data Retrieval
The script sends a GET request to a specific Financial Express URL with a defined `User-Agent` header to mimic a browser and avoid access blocks.

### 2. Parsing
The `find_the_price` function locates the HTML `<table>` element, iterating through table rows (`<tr>`) to map city names to their respective LPG price strings.

### 3. Conversion
The `convert_to_int` function processes the raw strings. It uses the `ExtractNumbers` class to isolate the numerical price, converting it into a format suitable for mathematical plotting.

### 4. Visualization
Finally, `plot_data` creates a line graph:
* **X-Axis:** City names.
* **Y-Axis:** Price in INR.
* **Blue Line:** Domestic LPG rates.
* **Green Line:** Commercial LPG rates.

---

## Usage

Simply run the script from your terminal:

```bash
python fuel_price.py
```

> **Note:** The plotting window will open automatically once the data has been processed. The figure size is optimized for a wide view (`20x5`) to accommodate multiple city labels.

---

## !Disclaimer!
This script is for educational purposes. Web scraping should always be performed in accordance with the website's `robots.txt` policy and terms of service.
