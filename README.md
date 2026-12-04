![alt text](image.png)

# IST 242 – Assignment 3: Vehicle Hierarchy

An object-oriented vehicle hierarchy in Python.

## Classes
- `Manufacturer` – name and country
- `AutoModel` – model name, production status, release years
- `Vehicle` (abstract) – shared behavior; comparable by release year
- `Sedan` – always 4 wheels
- `Truck` – 4 wheels, or 6 if it is a dually
- `Garage` – holds vehicles; supports sorting by release year

## Run
```
python main.py
```

## Test
```
pip install -r requirements.txt
pytest -v
```