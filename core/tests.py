from browser import get_browser
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from django.contrib.staticfiles.testing import StaticLiveServerTestCase


class CoreTests(StaticLiveServerTestCase):
    def setUp(self):
        self.browser = get_browser()
        return super().setUp()

    def tearDown(self):
        self.browser.quit()
        return super().tearDown()


class TestesPraticos(CoreTests):
    def test_login_protheus(self):
        assert self.browser is not None, "get_browser() retonou None"
        assert isinstance(self.browser, WebDriver), \
            f"browser deveria ser um objeto WebDriver, porém é {str(type(self.browser))}"
        self.browser.get("http://localhost:4321/")
        wait = WebDriverWait(self.browser, 15)
        host = wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "wa-dialog.startParameters")
            )
        )
        # self.browser.find_element(By.CSS_SELECTOR, "wa-dialog.startParameters")
        shadow = host.shadow_root
        btn_ok = shadow.find_element(By.CSS_SELECTOR, "wa-button[part='btn-ok']")
        btn_ok.click()

        # botao_fechar (resolução de tela)
        try:
            host = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "wa-panel#COMP3002")
                )
            )
            # self.browser.find_element(By.CSS_SELECTOR,"wa-panel#COMP3002")
            shadow = host.shadow_root
        except Exception as e:
            print(str(e))

        # TELA DE LOGIN
        host = wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "wa-webview#COMP3010")
            )
        )
        shadow = host.shadow_root
        iframe = WebDriverWait(shadow, 10).until(
            lambda s: s.find_element(By.CSS_SELECTOR, "iframe")
        )
        self.browser.switch_to.frame(iframe)
        login = self.browser.find_element(By.CSS_SELECTOR, "input[name='login']")
        login.clear()
        self.browser.execute_script("""
            const el = arguments[0];
            el.focus();
            el.value = arguments[1];
            el.dispatchEvent(new KeyboardEvent('keydown', { bubbles: true }));
            el.dispatchEvent(new Event('input', { bubbles: true }));
            el.dispatchEvent(new Event('change', { bubbles: true }));
            el.dispatchEvent(new KeyboardEvent('keyup', { bubbles: true }));
        """, login, "ADMIN")
        pwd = self.browser.find_element(By.CSS_SELECTOR, "input[name='password']")
        pwd.clear()
        self.browser.execute_script("""
            const el = arguments[0];
            el.focus();
            el.value = arguments[1];
            el.dispatchEvent(new KeyboardEvent('keydown', { bubbles: true }));
            el.dispatchEvent(new Event('input', { bubbles: true }));
            el.dispatchEvent(new Event('change', { bubbles: true }));
            el.dispatchEvent(new KeyboardEvent('keyup', { bubbles: true }));
        """, pwd, "Admin@123")

        btn_entrar = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "button[p-kind='primary']")
            ) 
        )
        btn_entrar.click()
        ...
