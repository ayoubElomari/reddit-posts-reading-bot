from selenium import webdriver
from selenium.webdriver.common.by import By
from .functionalities import screenshot, get_voice
import time

def get_post(post):
    # Opening URL
    driver = webdriver.Chrome()
    driver.get(post['url'])
    time.sleep(2)

    # Getting title
    header = driver.find_element(By.TAG_NAME, 'shreddit-post')
    header_screenshot = screenshot(header)

    # Asking and getting comment
    choose_comment = int(input('Which Comment?: '))
    comment = driver.find_element(By.XPATH, f'//*[@id="comment-tree"]/shreddit-comment[{choose_comment}]')
    comment_content = ".".join(list(map(lambda x: x.text, comment.find_elements(By.TAG_NAME, "p"))))


    # Returning data
    result_data = {
        "title": post["title"],
        "screenshot": header_screenshot,
        "audio": get_voice(post["title"]),
        "comment": {
            "content": comment_content,
            "screenshot": screenshot(comment),
            "audio": get_voice(comment_content)
        }
    }

    driver.close()
    return result_data