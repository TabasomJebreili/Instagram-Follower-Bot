from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException, ElementClickInterceptedException
import time
import os
from dotenv import load_dotenv

load_dotenv()

INSTAGRAM_EMAIL = os.getenv("INSTAGRAM_EMAIL")
INSTAGRAM_PASSWORD = os.getenv("INSTAGRAM_PASSWORD")
SIMILAR_ACCOUNT = os.getenv("SIMILAR_ACCOUNT")


class InstaFollower:

    def __init__(self):
        options = webdriver.ChromeOptions()
        options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=options)

    def login(self):
        self.driver.get("https://www.instagram.com/accounts/login/")
        time.sleep(3)
        try:
            cookie_button = self.driver.find_element(By.XPATH, value='//button[contains(text(), "Allow all cookies")]')
            cookie_button.click()
        except NoSuchElementException:
            pass
        time.sleep(2)
        email_input = self.driver.find_element(By.CSS_SELECTOR, value="input[aria-label*='username']")
        email_input.send_keys(INSTAGRAM_EMAIL)
        password_input = self.driver.find_element(By.CSS_SELECTOR, value="input[aria-label='Password']")
        password_input.send_keys(INSTAGRAM_PASSWORD, Keys.ENTER)
        time.sleep(9)
        not_now_login = self.driver.find_element(By.XPATH, value='//div[contains(text(), "Not now")]')
        not_now_login.click()
        time.sleep(7)

    def find_followers(self):
        search_button = self.driver.find_element(By.CSS_SELECTOR, value="a[href='#']")
        search_button.click()
        search_bar = self.driver.find_element(By.CSS_SELECTOR, value="input[aria-label='Search input']")
        search_bar.send_keys(SIMILAR_ACCOUNT)
        time.sleep(2)
        that_account = self.driver.find_element(By.XPATH, value=f"//a[contains(@href, {SIMILAR_ACCOUNT})]")
        that_account.click()
        time.sleep(10)
        followers = self.driver.find_element(By.XPATH, value="//a[contains(@href, 'followers')]")
        followers.click()
        time.sleep(5)

    def follow(self):
        for i in range(5):
            follower_div = self.driver.find_element(By.XPATH, value='/html/body/div[5]/div[2]/div/div/div[1]'
                                                                           '/div/div[2]/div/div/div/div/div[2'
                                                                           ']/div/div/div[3]')
            self.driver.execute_script("arguments[0].scrollTop += 700", follower_div)
            time.sleep(3)
            follow_buttons = self.driver.find_elements(By.XPATH, value="//button[.//div[text()='Follow']]")
            for follower in follow_buttons:
                try:
                    follower.click()
                    time.sleep(1)
                except ElementClickInterceptedException:
                    cancel_button = self.driver.find_element(By.XPATH, value='//button[contains(text(), "Cancel")]')
                    cancel_button.click()


insta_bot = InstaFollower()
insta_bot.login()
insta_bot.find_followers()
insta_bot.follow()
