from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
import csv

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://coinmarketcap.com/")

while True:
    time.sleep(10)

    with open("crypto_prices.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Symbol", "Price"])

        for i in range(1, 11):
            full_text = driver.find_element(By.XPATH, f'//table/tbody/tr[{i}]/td[3]').text
            price = driver.find_element(By.XPATH, f'//table/tbody/tr[{i}]/td[4]').text

            parts = full_text.split('\n')

            if len(parts) >= 2:
                name = parts[0]
                symbol = parts[-1]

                writer.writerow([name, symbol, price])
                print(name, symbol, price)

    print("Updated ✔️ waiting 60 seconds...\n")
    time.sleep(60)