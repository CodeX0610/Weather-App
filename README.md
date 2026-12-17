# 🌤️ Weather App

A clean, cross-platform desktop **Weather App** built with **Python**, **PyQt5**, and the **OpenWeatherMap API**. Look up current weather conditions for any city worldwide with encrypted HTTPS requests and clear error handling.

---

## ✨ Features
- Real-time current weather lookup by city name (temperature, feels-like, humidity, wind speed, and atmospheric pressure)
- Clean card-style **PyQt5** desktop interface
- Keyboard-friendly search (press **Enter** or click **Get Weather**)
- Encrypted **HTTPS** API requests with timeouts and clear error messages
- Environment-based API key configuration (no hardcoded secrets)

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.8+
- A free API key from [OpenWeatherMap](https://openweathermap.org/api)

### Steps
```bash
# Clone the repository
git clone https://github.com/CodeX0610/Weather-App.git

# Navigate into the project directory
cd Weather-App

# Install dependencies
pip install -r requirements.txt
```

### Configure Your API Key
Set the `OPENWEATHERMAP_API_KEY` environment variable before running the app:

* **Linux / macOS:**
  ```bash
  export OPENWEATHERMAP_API_KEY="your_api_key_here"
  python3 Weather.py
  ```
* **Windows (PowerShell):**
  ```powershell
  $env:OPENWEATHERMAP_API_KEY="your_api_key_here"
  python Weather.py
  ```

---

## 🚀 Usage
1. Launch the application with `Weather.py`.
2. Type a city name (e.g., `Agartala`, `London`, `New York`).
3. Press **Enter** or click **Get Weather** to view current conditions.

---

## 🧑‍💻 Author
- [CodeX0610](https://github.com/CodeX0610)

---

## 🤝 Contributing
Contributions are welcome!
1. Fork the repository
2. Create a new branch (`git checkout -b feature-xyz`)
3. Commit your changes
4. Open a Pull Request

---

## 📜 License
This project is licensed under the [MIT License](LICENSE).
