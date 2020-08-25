# Privacy Analyzer

This project is currently in active development.

## Goal

The goal of this project is to create a intuitive and easy-to-understand web application that can easely and directly tell the user FAST how a specific Privacy Policy will distribute their data.

## How to start the server for debugging and writing code

(ASSUMING YOU HAVE PYTHON3 INSTALLED!)

You first create a virtual environment:

`$ python3 -m venv pp_env`

Then you install all neccessary tools via the `requirements.txt`:

`$ python3 -m pip install -r requirements.txt`

Create database:

`$ python3 manage.py makemigrations`
`$ python3 manage.py migrate`

Then just start the server up at `localhost:8000`:

`$ python3 manage.py runserver 8000`

And your server SHOULD be running! :)

## Authors

[LauritsLL](https://github.com/LauritsLL)
[VamBird](https://github.com/VamBird)
[JohnBowie420](https://github.com/JohnBowie420)