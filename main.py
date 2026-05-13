import webview
with open("app.html", encoding="utf-8") as f:
    HTML = f.read()
if __name__ == "__main__":
    webview.create_window("Good Morning", html=HTML, width=640, height=840, resizable=True, min_size=(420,600))
    webview.start()
