import sys
import requests
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton
from PyQt5.QtCore import Qt 

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel("enter city name:", self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("get weather", self)
        self.temperature_label = QLabel("70°F", self)
        self.emoji_label = QLabel("☀️", self)
        self.description_label = QLabel("sunny", self)
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("weather app")

        vbox = QVBoxLayout()
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)

        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)

        # Corrected capitalization
        self.city_label.setObjectName("city_label")
        self.temperature_label.setObjectName("temperature_label")
        self.emoji_label.setObjectName("emoji_label")
        self.city_input.setObjectName("city_input")
        self.get_weather_button.setObjectName("get_weather_button")
        self.description_label.setObjectName("description_label")

        # Original stylesheet preserved
        self.setStyleSheet("""
            QLabel, QPushButton{
                font-family: "calibri";
            }
            QLabel#city_label{
                font-size: 40px;
                font-style: italic;
            }
            QLineEdit#city_input{
                font-size: 40px;
            }
            QPushButton#get_weather_button{
                font-size: 30px;
                font-weight: bold;
            }
            QLabel#temperature_label{
                font-size: 75px;
            }
            QLabel#emoji_label{
                font-size: 100px;
            }
            QLabel#description_label{
                font-size: 25px;
            }
        """)

        # Connect button to method
        self.get_weather_button.clicked.connect(self.get_weather)

    def get_weather(self):
        api_key = "adc253b949b48220e8ba4d05174923e0"
        city_name = self.city_input.text().strip()
        if not city_name:
            self.display_error("please enter a city name")
            return

        # Correct URL with your API key
        complete_url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=imperial"

        try:
            response = requests.get(complete_url)
            data = response.json()

            if data.get("cod") == 200:
                self.display_weather(data) 
            else:
                self.display_error(data.get("message", "Unknown error"))
 
        except requests.exceptions.RequestException:
            self.display_error("an error occurred:\nplease try again later") 

    def display_error(self, message):
        self.temperature_label.setStyleSheet("font-size: 30px;")
        self.temperature_label.setText(message)
        self.emoji_label.clear()
        self.description_label.clear()   
    def display_weather(self, data):        
        temperature_f = data["main"]["temp"]
        weather_id = data["weather"][0]["id"]
        weather_description = data["weather"][0]["description"]

        self.temperature_label.setText(f"{temperature_f:.0f}°F")
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        self.description_label.setText(weather_description)

    @staticmethod 
    def get_weather_emoji(weather_id):
        if 200 <= weather_id < 232:   
            return "⛈️"
        elif 300 <= weather_id < 321:
            return "🌦️"
        elif 500 <= weather_id < 531:
            return "🌧️"
        elif 600 <= weather_id < 622:
            return "❄️"
        elif 700 <= weather_id < 781:
            return "🌫️"
        elif weather_id == 800:
            return "☀️"
        elif 801 <= weather_id < 805:
            return "☁️"
        else:
            return "🌈"

if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())
