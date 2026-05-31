# Week 1 Assignment - Thirumalasetty Swapna

This project contains two Python applications: a Smart Student Assistant and a Weather API application.

## Project Structure

```
Week1_Assignment_surya/
├── main.py              # Smart Student Assistant
├── api_task.py          # Weather API Application
├── tips.json            # Study tips and motivation quotes data
├── output.txt           # Log file for storing user outputs
├── assets/              # Asset files
├── screenshots/         # Screenshot directory
└── README.md            # This file
```

## Applications

### 1. Smart Student Assistant (main.py)

An interactive assistant that provides study tips, motivation quotes, and displays current date/time.

**Features:**
- Display study tips to help improve learning efficiency
- Show motivational quotes for encouragement
- Display current date and time
- Save all outputs to a log file (output.txt)

**Usage:**
```bash
python main.py
```

**How it works:**
1. Enter your name when prompted
2. Choose from the menu:
   - Option 1: Generate Study Tip
   - Option 2: Generate Motivation Quote
   - Option 3: Display Current Date & Time
   - Option 4: Exit

### 2. Weather API Application (api_task.py)

Fetches real-time weather information for any city using the WeatherAPI.

**Features:**
- Get current weather conditions for any city
- Display temperature, humidity, and wind speed
- Show weather condition description
- Handles invalid city names gracefully

**Weather Information Displayed:**
- City name and country
- Current temperature (in °C)
- Humidity percentage
- Weather condition
- Wind speed (in km/h)

**Usage:**
```bash
python api_task.py
```

**How it works:**
1. Run the script
2. Enter a city name when prompted
3. View the live weather report

**Note:** The application requires an active internet connection and uses the WeatherAPI service.

## Data Files

### tips.json
Contains study tips and motivation quotes used by the Smart Student Assistant:
- **study_tips**: Array of study techniques and tips
- **motivation_quotes**: Array of inspirational quotes

### output.txt
Log file that stores all user interactions and generated content from the Smart Student Assistant in the format:
```
{username}: {generated_output}
```

## Requirements

- Python 3.x
- `requests` library (for Weather API)
  ```bash
  pip install requests
  ```

## Installation

1. Clone or download this repository
2. Install required dependencies:
   ```bash
   pip install requests
   ```

## Author

Surya

## Date

May 31, 2026
