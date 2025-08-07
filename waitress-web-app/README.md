# Waitress Web Application

This project is a simple web application built using Flask and served with Waitress. Below are the instructions for setting up and running the application.

## Project Structure

```
waitress-web-app
├── app
│   ├── __init__.py
│   └── routes.py
├── run_waitress.py
├── requirements.txt
└── README.md
```

## Requirements

To run this application, you need to have Python installed on your machine. You can install the required packages using the following command:

```
pip install -r requirements.txt
```

## Running the Application

To start the application using Waitress, run the following command:

```
python run_waitress.py
```

The application will be accessible at `http://localhost:8080`.

## Endpoints

- **GET /**: The main route that displays the homepage.
- Additional routes can be defined in `app/routes.py`.

## License

This project is licensed under the MIT License.