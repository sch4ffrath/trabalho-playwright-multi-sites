from playwright.sync_api import Page, expect

# 1 - GitHub
def test_github(page: Page):
    page.goto("https://github.com/login")
    usuario = page.get_by_label("Username or email address")
    usuario.fill("teste")
    expect(usuario).to_be_visible()
    expect(usuario).to_have_value("teste")

# 2 - Wikipedia
def test_wikipedia(page: Page):
    page.goto("https://www.wikipedia.org/")
    pesquisa = page.get_by_role("searchbox")
    pesquisa.fill("Playwright")
    expect(pesquisa).to_have_value("Playwright")

# 3 - SauceDemo
def test_saucedemo(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.locator('[data-test="username"]').fill("standard_user")
    page.locator('[data-test="password"]').fill("secret_sauce")
    page.locator('[data-test="login-button"]').click()
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator(".title")).to_have_text("Products")

# 4 - Hacker News
def test_hackernews(page: Page):
    page.goto("https://news.ycombinator.com/")
    page.get_by_text("login").click()
    expect(page).to_have_url("https://news.ycombinator.com/login?goto=news")

# 5 - HerokuApp
def test_heroku(page: Page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox = page.locator("input[type='checkbox']").first
    checkbox.check()
    expect(checkbox).to_be_checked()