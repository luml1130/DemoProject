from behave import given, when, then
from selenium.webdriver.common.by import By


@given('我处于登录页面')
def step_impl(context):
    context.driver.get("http://127.0.0.1:8080/login")

@when('我输入用户名 "{username}" 和密码 "{password}"')
def step_impl(context, username, password):
    user_field = context.driver.find_element(By.ID, "username")
    pass_field = context.driver.find_element(By.ID, "password")
    user_field.clear()
    user_field.send_keys(username)
    pass_field.clear()
    pass_field.send_keys(password)

@when('我点击登录按钮')
def step_impl(context):
    login_btn = context.driver.find_element(By.ID, "login-btn")
    login_btn.click()

@then('我应该看到欢迎信息 "{expected_msg}"')
def step_impl(context, expected_msg):
    welcome_text = context.driver.find_element(By.CLASS_NAME, "welcome-msg").text
    assert expected_msg in welcome_text, f"期望 '{expected_msg}'，实际 '{welcome_text}'"

@then('我应该看到错误提示 "{expected_error}"')
def step_impl(context, expected_error):
    error_text = context.driver.find_element(By.CLASS_NAME, "error-msg").text
    assert expected_error in error_text, f"期望 '{expected_error}'，实际 '{error_text}'"
