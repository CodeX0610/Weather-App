"""
Weather.py

A modern, cross-platform desktop Weather App built with PyQt5 and the OpenWeatherMap API.

Setup:
    Set the OPENWEATHERMAP_API_KEY environment variable before running, e.g.:
      - Linux/macOS: export OPENWEATHERMAP_API_KEY="your_api_key_here"
      - Windows (PowerShell): $env:OPENWEATHERMAP_API_KEY="your_api_key_here"

Author: CodeX0610
"""

import os
import sys
import requests
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QApplication,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

API_URL = "https://api.openweathermap.org/data/2.5/weather"
REQUEST_TIMEOUT = 10


def get_api_key() -> str:
    """Read the OpenWeatherMap API key from the environment."""
    return os.getenv("OPENWEATHERMAP_API_KEY", "").strip()


def get_weather(city: str, api_key: str) -> dict:
    """Fetch current weather data for a city from the OpenWeatherMap API over HTTPS."""
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric",
    }
    try:
        response = requests.get(API_URL, params=params, timeout=REQUEST_TIMEOUT)
        try:
            data = response.json()
        except ValueError:
            return {"error": f"Unexpected non-JSON response (HTTP {response.status_code})."}

        if response.status_code == 200:
            return data
        message = data.get("message", f"HTTP {response.status_code}").capitalize()
        return {"error": message, "status_code": response.status_code}
    except requests.Timeout:
        return {"error": "Request timed out. Please check your internet connection."}
    except requests.RequestException as exc:
        return {"error": f"Network error: {exc}"}


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Weather App")
        self.setMinimumWidth(420)
        self._build_ui()

    def _build_ui(self):
        self.setStyleSheet(
            """
            QWidget {
                background-color: #f4f7fb;
                color: #1f2937;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            QLineEdit {
                background-color: #ffffff;
                border: 1px solid #cbd5e1;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 13px;
            }
            QLineEdit:focus {
                border: 1.5px solid #2563eb;
            }
            QPushButton {
                background-color: #2563eb;
                color: #ffffff;
                border: none;
                border-radius: 8px;
                padding: 8px 16px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #1d4ed8;
            }
            QPushButton:disabled {
                background-color: #93c5fd;
            }
            QFrame#card {
                background-color: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 12px;
            }
            """
        )

        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        # Title
        title = QLabel("Weather App")
        title.setFont(QFont("Arial", 20, QFont.Bold))
        title.setStyleSheet("color: #1d4ed8;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Search bar
        search_layout = QHBoxLayout()
        search_layout.setSpacing(8)

        self.city_input = QLineEdit()
        self.city_input.setPlaceholderText("Enter city name (e.g., Agartala, London)...")
        self.city_input.returnPressed.connect(self.show_weather)
        search_layout.addWidget(self.city_input)

        self.button = QPushButton("Get Weather")
        self.button.clicked.connect(self.show_weather)
        search_layout.addWidget(self.button)
        layout.addLayout(search_layout)

        # Weather card
        card = QFrame()
        card.setObjectName("card")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(16, 16, 16, 16)

        self.result = QLabel("Enter a city name to view the current weather.")
        self.result.setFont(QFont("Arial", 12))
        self.result.setWordWrap(True)
        self.result.setAlignment(Qt.AlignCenter)
        self.result.setStyleSheet("background-color: transparent; border: none;")
        card_layout.addWidget(self.result)

        layout.addWidget(card)
        self.setLayout(layout)

    def show_weather(self):
        city = self.city_input.text().strip()
        if not city:
            self.result.setText("<span style='color:#b91c1c;'>Please enter a city name.</span>")
            return

        api_key = get_api_key()
        if not api_key:
            self.result.setText(
                "<span style='color:#b91c1c;'><b>API key not set.</b></span><br>"
                "Set the <code>OPENWEATHERMAP_API_KEY</code> environment variable and try again."
            )
            return

        self.button.setEnabled(False)
        self.result.setText("Fetching weather data...")
        QApplication.processEvents()

        try:
            data = get_weather(city, api_key)
        finally:
            self.button.setEnabled(True)

        if data.get("cod") == 200:
            name = data.get("name", city.title())
            country = data.get("sys", {}).get("country", "")
            location = f"{name}, {country}" if country else name

            temp = data["main"]["temp"]
            feels = data["main"]["feels_like"]
            humid = data["main"]["humidity"]
            pressure = data["main"]["pressure"]
            desc = data["weather"][0]["description"].title()
            wind = data["wind"]["speed"]

            self.result.setText(
                f"<div style='text-align:center;'>"
                f"<h2 style='margin:0; color:#1e3a8a;'>{location}</h2>"
                f"<p style='font-size:28px; font-weight:bold; margin:8px 0;'>{temp:.1f}°C</p>"
                f"<p style='font-size:14px; color:#475569; margin:0 0 12px 0;'>{desc}</p>"
                f"<p style='margin:4px 0;'><b>Feels like:</b> {feels:.1f}°C</p>"
                f"<p style='margin:4px 0;'><b>Humidity:</b> {humid}%</p>"
                f"<p style='margin:4px 0;'><b>Wind:</b> {wind} m/s</p>"
                f"<p style='margin:4px 0;'><b>Pressure:</b> {pressure} hPa</p>"
                f"</div>"
            )
        else:
            error_msg = data.get("error", "City not found or API error.")
            self.result.setText(f"<span style='color:#b91c1c;'><b>Error:</b> {error_msg}</span>")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = WeatherApp()
    window.show()
    sys.exit(app.exec_())
