# Python Intro Final Project - Filter Countries by Region 

A brief one- or two-sentence description of what this program does.
This program filters the countries by region. It will list the city (name), capital, region and the area. 
I did the cvs file, option B.git 
## API

This project uses the [RESTCOUNTRIES](API_URL = "https://api.restcountries.com/countries/v5") API.

## Installation

1. Clone this repository:
   ```bash
   git clone Code-the-Dream-School/python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python3 main.py
```

Describe what happens when the program runs — what prompt(s) appear and what the user can do.
 When run $python3 main.py the user will be promted to entered a region to list all countries on that region and the user will see the country, capital, region and area for each country. If there's no countries then it will let the user that there's no countries on that region.

## CLI Interactions

Describe each interaction your CLI supports. For example:
- My project only filters by region.
- **Filter by region** — enter a region name (for example, Asia or Africa)to see all matching records

## Data cleaning 
name is extracted from names.common and used .strip() to remove extra whitespace.
capital etracted from capitals[0].name, used .strip() to remove whitespace.
region is extracted from region, used .strip() to remove whitespace.
area is extracted from area.kilometers, areas that are missing or are less or equal to zero are excluded. 

