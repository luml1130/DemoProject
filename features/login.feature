Feature: 用户登录功能
  作为用户
  我想要登录系统
  以便访问我的个人账户

  Scenario: 使用正确凭据登录成功
    Given 我处于登录页面
    When 我输入用户名 "admin" 和密码 "123456"
    And 我点击登录按钮
    Then 我应该看到欢迎信息 "Welcome, admin"

  Scenario: 使用错误凭据登录失败
    Given 我处于登录页面
    When 我输入用户名 "admin" 和密码 "wrong_password"
    And 我点击登录按钮
    Then 我应该看到错误提示 "用户名或密码错误"
