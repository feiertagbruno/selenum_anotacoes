from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from time import sleep

ROOT_DIR = Path(__file__).parent
CHROMEDRIVER_NAME = 'chromedriver.exe'
CHROMEDRIVER_PATH = ROOT_DIR / 'chromedriver' / CHROMEDRIVER_NAME


def get_browser(*options):
    chrome_options = webdriver.ChromeOptions()
    options_necessarios = ["--disble-gpu", "--start-maximized"]
    # "--window-size=1920,1080"
    for option in options_necessarios:
        chrome_options.add_argument(option)

    if options is not None:
        for option in options:
            if option not in options_necessarios:
                chrome_options.add_argument(option)

    # opções disponiveis
    # --headless
    chrome_service = Service(executable_path=CHROMEDRIVER_PATH)
    browser = webdriver.Chrome(service=chrome_service, options=chrome_options)
    return browser


if __name__ == '__main__':
    browser = get_browser()
    browser.get("http://localhost:4321/")
    sleep(5)
    browser.quit()
