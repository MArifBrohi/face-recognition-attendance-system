from selenium import webdriver
import time

# Open the browser
driver = webdriver.Chrome()
driver.get('https://www.google.com')

# Find the search box
search_box = driver.find_element_by_name('q')
time.sleep(2)
driver.close()
