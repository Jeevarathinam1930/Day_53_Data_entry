from bs4 import BeautifulSoup
from selenium import webdriver
import requests
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.by import By
website_url="https://appbrewery.github.io/Zillow-Clone/"
google_form_url="https://docs.google.com/forms/d/e/1FAIpQLSfq7PAFi1sciPXh7IPz_J8G9z09wuvr_dZtma1wUNM_R144YQ/viewform?usp=publish-editor"
class Data_entery:
    def data_harvesting(self):
        try:
            response=requests.get(url=website_url)
            data=response.text
            soup=BeautifulSoup(data,"html.parser")
            list_of_place=soup.find_all(class_="StyledPropertyCardDataArea-anchor")
            list_of_link=soup.find_all(class_="StyledPropertyCardDataArea-anchor")
            list_of_price=soup.find_all(class_="StyledPropertyCardDataArea-fDSTNn")
            self.link_list=[link.get('href') for link in list_of_link ]
            self.address_list=[add.getText().strip().replace("|","") for add in list_of_place]
            self.rent_list=[price.getText().strip().replace("+","").replace("1bd","").replace("/mo","").replace("1 bd","") for price in list_of_price]
        except Exception as e:
            print(e)
    def google_sheets(self):
        driver_options=webdriver.ChromeOptions()
        success=1
        driver_options.add_experimental_option("detach",True)
        self.driver=webdriver.Chrome(options=driver_options)
        self.driver.get(url=google_form_url)
        self.wait=WebDriverWait(self.driver,5)
        count=len(self.rent_list)
        for i in range(count):
            try:
                self.answer_address=self.wait.until(ec.presence_of_element_located((By.XPATH,'/html/body/div/div[2]/form/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')))
                self.answer_address.send_keys(self.address_list[i])
                self.answer_rent=self.wait.until(ec.presence_of_element_located((By.XPATH,'/html/body/div/div[2]/form/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input')))
                self.answer_rent.send_keys(self.rent_list[i])
                self.answer_link=self.wait.until(ec.presence_of_element_located((By.XPATH,'/html/body/div/div[2]/form/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input')))
                self.answer_link.send_keys(self.link_list[i])
                self.submit=self.wait.until(ec.element_to_be_clickable((By.XPATH,'/html/body/div/div[2]/form/div[2]/div/div[3]/div[1]/div[1]/div/span/span')))
                self.submit.click()
                self.another_response=self.wait.until(ec.presence_of_element_located((By.XPATH,'/html/body/div[1]/div[2]/div[1]/div/div[4]/a')))
                self.another_response.click()
            except Exception as e:
                success=0
                print(e)
        if success == 1:
            print("All the details are entered correctly in google form")
data_entry_bot=Data_entery()
data_entry_bot.data_harvesting()
data_entry_bot.google_sheets()
data_entry_bot.driver.close()
