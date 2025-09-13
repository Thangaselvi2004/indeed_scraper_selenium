import time
import random
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from fake_useragent import UserAgent

# -----------------------------
# CONFIGURATION
# -----------------------------
JOB_KEYWORD = "Python Developer"
JOB_LOCATION = "Chennai"
MAX_PAGES = 3   # how many pages to scrape

# -----------------------------
# SETUP SELENIUM WITH FAKE USER AGENT
# -----------------------------
print("⚙ Setting up Chrome options...")
ua = UserAgent()
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_experimental_option("detach", True)  # ✅ keeps Chrome open
options.add_argument(f"user-agent={ua.random}")   # random browser identity

print("🚀 Starting Chrome browser...")
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)
print("✅ Chrome started successfully!")

url = f"https://in.indeed.com/jobs?q={JOB_KEYWORD}&l={JOB_LOCATION}"
print(f"🌍 Opening URL: {url}")
driver.get(url)

jobs = []

# -----------------------------
# SCRAPE JOBS
# -----------------------------
for page in range(MAX_PAGES):
    print(f"📄 Scraping page {page+1}/{MAX_PAGES}...")
    time.sleep(random.uniform(3, 7))

    job_cards = driver.find_elements(By.CLASS_NAME, "result")

    for job in job_cards:
        try:
            title = job.find_element(By.CLASS_NAME, "jobTitle").text
        except:
            title = ""

        try:
            company = job.find_element(By.CLASS_NAME, "companyName").text
        except:
            company = ""

        try:
            location = job.find_element(By.CLASS_NAME, "companyLocation").text
        except:
            location = ""

        try:
            salary = job.find_element(By.CLASS_NAME, "salary-snippet").text
        except:
            salary = ""

        try:
            date_posted = job.find_element(By.CLASS_NAME, "date").text
        except:
            date_posted = ""

        jobs.append({
            "Title": title,
            "Company": company,
            "Location": location,
            "Salary": salary,
            "Date Posted": date_posted
        })

    # try going to next page
    try:
        next_button = driver.find_element(By.CSS_SELECTOR, "a[aria-label='Next']")
        next_button.click()
        print("➡ Moving to next page...")
    except:
        print("🚫 No more pages or blocked by Indeed.")
        break

# -----------------------------
# SAVE DATA
# -----------------------------
if jobs:
    df = pd.DataFrame(jobs)
    df.to_excel("indeed_jobs.xlsx", index=False)
    df.to_csv("indeed_jobs.csv", index=False)
    df.to_json("indeed_jobs.json", orient="records", indent=4)
    print(f"✅ Scraping complete! {len(jobs)} jobs saved to indeed_jobs.xlsx / .csv / .json")
else:
    print("⚠ No jobs scraped. Maybe Indeed blocked the request.")

# -----------------------------
# ASK USER TO CLOSE OR KEEP OPEN
# -----------------------------
choice = input("Do you want to close the browser? (y/n): ").strip().lower()
if choice == "y":
    driver.quit()
    print("🔒 Browser closed.")
else:
    print("🖥 Browser will stay open. Close it manually when done.")
