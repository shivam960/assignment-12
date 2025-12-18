from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv

def scrape_quotes():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    
    driver = webdriver.Chrome(options=options)
    driver.get("https://quotes.toscrape.com/")
    wait = WebDriverWait(driver, 10)
    data = []
    
    while True:
        wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "quote")))
        quotes = driver.find_elements(By.CLASS_NAME, "quote")
        
        for q in quotes:
            data.append({
                "text": q.find_element(By.CLASS_NAME, "text").text,
                "author": q.find_element(By.CLASS_NAME, "author").text,
                "tags": ", ".join(t.text for t in q.find_elements(By.CLASS_NAME, "tag"))
            })
        
        try:
            next_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'li.next > a')))
            next_btn.click()
        except:
            break
    
    driver.quit()
    
    with open("selenium_quotes.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["text", "author", "tags"])
        writer.writeheader()
        writer.writerows(data)
    
    return len(data)

if __name__ == "__main__":
    print("Scraping quotes...")
    count = scrape_quotes()
    print(f"✓ Scraped {count} quotes → selenium_quotes.csv")