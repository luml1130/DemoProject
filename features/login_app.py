from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs
import argparse
import html


class LoginHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/login":
            self.send_error(404)
            return
        self._send_page()

    def do_POST(self):
        if self.path != "/login":
            self.send_error(404)
            return

        length = int(self.headers.get("Content-Length", "0"))
        form = parse_qs(self.rfile.read(length).decode("utf-8"))
        username = form.get("username", [""])[0]
        password = form.get("password", [""])[0]

        if username == "admin" and password == "123456":
            message = f'<p class="welcome-msg">Welcome, {html.escape(username)}</p>'
        else:
            message = '<p class="error-msg">用户名或密码错误</p>'

        self._send_page(message)

    def _send_page(self, message=""):
        page = f"""<!doctype html>
<html lang="zh-CN">
<head><meta charset="utf-8"><title>登录</title></head>
<body>
  <form method="post" action="/login">
    <label>用户名 <input id="username" name="username" autocomplete="username"></label>
    <label>密码 <input id="password" name="password" type="password" autocomplete="current-password"></label>
    <button id="login-btn" type="submit">登录</button>
  </form>
  {message}
</body>
</html>"""
        body = page.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main():
    parser = argparse.ArgumentParser(description="Run the local login demo.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()

    server = ThreadingHTTPServer((args.host, args.port), LoginHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
