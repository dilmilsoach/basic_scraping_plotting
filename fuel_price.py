import requests
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup
from extract_numbers import ExtractNumbers


def main():
	# link for extract html data
	htmldata = get_data("https://www.financialexpress.com/business/news/lpg-prices-in-delhi-mumbai-kolkata-chennai-and-11-more-cities-checknbsprates-here/4169385/")
	price_data_str = find_the_price(htmldata)
	price_data_int = convert_to_int(price_data_str)
	plot_data(price_data_int)

def get_data(url):
	webpage = requests.get(url, headers = {'User-Agent': 'Chrome/146.0.0.0'})
	return webpage.text

def find_the_price(htmldata):
	full_data_set = []
	soup = BeautifulSoup(htmldata, 'html.parser')
	table = soup.find('table')
	rows = table.find_all('tr')

	for row in rows:
		city = {}
		city_data = row.get_text(separator = '|').split('|')
		city["city"] = city_data[0]
		city["domestic_lpg"] = city_data[1]
		city["commercial_lpg"] = city_data[2]
		full_data_set.append(city)

	return full_data_set


def convert_to_int(data):
	final_data_set = []

	extractor = ExtractNumbers()
	for city_data in data:
		city = {}
		value1 = ""
		value2 = ""
		text = city_data["domestic_lpg"]
		value_first = extractor.extractNumbers(text)
		value1 += value_first[0]
		print(float(value1))
		text = city_data["commercial_lpg"]
		value_first = extractor.extractNumbers(text)
		value2 += value_first[0]
		print(float(value1))
		city["city"] = city_data["city"]
		city["domestic_lpg"] = value1
		city["commercial_lpg"] = value2
		final_data_set.append(city)
		print(final_data_set)

	del final_data_set[0]
	return final_data_set

def plot_data(data):
	plt.figure(figsize=(20,5))
	cities = [entry["city"] for entry in data]
	price_dom = [entry["domestic_lpg"] for entry in data]
	price_com = [entry["commercial_lpg"] for entry in data] 

	# Step 2: The Architect draws the bars
	plt.plot(cities, price_dom, color='skyblue')
	plt.plot(cities, price_com, color='green')
	plt.show()

if __name__ == "__main__":
	main()
