# Privacy Analyzer

This project is currently abandoned. Do not use.

## Goal

The goal of this project is to create a intuitive and easy-to-understand web application that can tell the user directly how a specific Privacy Policy will keep and use their data.

## How to start the server for debugging and writing code

(ASSUMING YOU HAVE PYTHON3 INSTALLED!)

A single command for the lazy:

`$ python3 -m venv pp_env && pp_env\Scripts\activate && python3 -m pip install -r requirements.txt && python3 manage.py makemigrations && python3 manage.py migrate && python3 manage.py runserver 8000`

Windows:

`python -m venv pp_env && pp_env\Scripts\activate && python -m pip install -r requirements.txt && python manage.py makemigrations && python manage.py migrate && python manage.py runserver 8000`

---

You first create a virtual environment:

`$ python3 -m venv pp_env`

Activate the virtual environment:

Windows: `$ pp_env\Scripts\activate`

Linux: `$ source pp_env/bin/activate`

Then you install all neccessary tools via the `requirements.txt`:

`$ python3 -m pip install -r requirements.txt`

Make migrations and create database:

`$ python3 manage.py makemigrations && python3 manage.py migrate`

Then just start the server up at `localhost:8000`:

`$ python3 manage.py runserver 8000`

And your server SHOULD be running! :)

## Authors

[LauritsLL](https://github.com/LauritsLL)

[VamBird](https://github.com/VamBird)

[JohnBowie420](https://github.com/JohnBowie420)
