import sys
import requests
from PyQt5.QtWidgets import (QApplication,QWidget,QLabel,QLineEdit,QPushButton,QVBoxLayout)
from PyQt5.QtCore import Qt

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel("Enter city name : ",self)
        self.city_input = QLineEdit(self)
        self.get_weather_button = QPushButton("Get Weather",self)
        self.temparature_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.description_label = QLabel(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Weather App")

        vbox = QVBoxLayout()

        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_weather_button)
        vbox.addWidget(self.temparature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)
        

        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temparature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.get_weather_button.clicked.connect(self.get_weather)   

    def get_weather(self):
        api_key = "d8b76b1c65cd66f51f404c3257050b20"
        city = self.city_input.text()
        url =f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
        response = requests.get(url)
        if response.status_code == 200:
            data=response.json()
            temp_k = data['main']['temp']
            temp_c = temp_k - 273.15
            desc = data['weather'][0]['description']
            print(f"\nweather in {city.capitalize()} :")
            print(f"Temperature in kelvin : {temp_k} K")
            print(f"Temperature in celcius : {temp_c}°C") 
            print(f"Condition: {desc.capitalize()}")
        else:
            print("City not found. Please check your spelling.")

        response = requests.get(url)
        data = response.json()

if __name__ == "__main__":
    app=QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())


