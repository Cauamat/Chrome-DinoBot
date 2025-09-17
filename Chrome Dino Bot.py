from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


# ---- SETUP SELENIUM ----
options = webdriver.ChromeOptions()
options.add_argument("--disable-infobars")
options.add_argument("--mute-audio")
options.add_argument("--disable-extensions")

driver = webdriver.Chrome(options=options)
driver.get("https://chromedino.com/")   

time.sleep(2)


body = driver.find_element(By.TAG_NAME, "body")
body.send_keys(Keys.SPACE)


while True:
    game_over = driver.execute_script("return Runner.instance_.crashed")
    game_speed = driver.execute_script("return Runner.instance_.currentSpeed")

    if game_over:
        print("Game Over!")
        break


    obstacles = driver.execute_script("return Runner.instance_.horizon.obstacles")

    if obstacles:
        obs = obstacles[0]
        x_pos = obs["xPos"]
        width = obs["width"]

        if 0 < x_pos < 150:   
            body.send_keys(Keys.SPACE)

    time.sleep(0.05)

driver.quit()