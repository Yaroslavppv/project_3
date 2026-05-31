# Импорт встроенной библиотеки для работы веб-сервера
from http.server import BaseHTTPRequestHandler, HTTPServer
import time
import os

# Для начала определим настройки запуска
hostName = "localhost" # Адрес для доступа по сети
serverPort = 8080 # Порт для доступа по сети

class MyServer(BaseHTTPRequestHandler):
    """
        Специальный класс, который отвечает за
        обработку входящих запросов от клиентов
    """
    def do_GET(self):
        """
        Метод для обработки входящих GET-запросов
        """
        self.send_response(200) # Отправка кода ответа
        self.send_header("Content-type", "text/html; charset=utf-8") # Отправка типа данных, который будет передаваться
        self.end_headers() # Завершение формирования заголовков ответа
        try:
            base_path = os.path.dirname(__file__)
            file_path = os.path.join(base_path, "contacts.html")
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            self.wfile.write(bytes(content, "utf-8"))
        except FileNotFoundError:
            self.wfile.write(bytes("Файл не найден!", "utf-8"))

if __name__ == "__main__":
    # Инициализация веб-сервера, который будет по заданным параметрах в сети
    # принимать запросы и отправлять их на обработку специальному классу, который был описан выше
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        # Cтарт веб-сервера в бесконечном цикле прослушивания входящих запросов
        webServer.serve_forever()
    except KeyboardInterrupt:
        # Корректный способ остановить сервер в консоли через сочетание клавиш Ctrl + C
        pass

    # Корректная остановка веб-сервера, чтобы он освободил адрес и порт в сети, которые занимал
    webServer.server_close()
    print("Server stopped.")