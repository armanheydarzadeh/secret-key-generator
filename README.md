# secret-key-generator
🔐 Secret Key Generator

A lightweight web-based application built with Python for generating secure, URL-safe secret keys.

The application uses Python's built-in "secrets" module to generate cryptographically strong random tokens and provides a simple web interface with one-click copy functionality.

✨ Features

- Secure Key Generation: Uses Python's "secrets" module for cryptographically strong random token generation.
- Customizable Token Length: Supports specifying the token length through a URL query parameter.
- URL-Safe Tokens: Generates tokens suitable for use in web applications and authentication workflows.
- One-Click Copy: Easily copy generated secret keys to the clipboard.
- Lightweight Web Interface: Built with the Bottle micro-framework.

🛠️ Technologies Used

- Python
- Bottle
- Secrets
- HTML
- JavaScript

📦 Installation

1. Clone the repository:

git clone https://github.com/armanheydarzadeh/secret-key-generator.git

2. Navigate to the project directory:

cd secret-key-generator

3. Install the required dependency:

pip install bottle

▶️ Usage

Run the application:

python main.py

Open your browser and navigate to:

http://localhost:8080

The application generates a secure secret token with a default parameter of 32 bytes.

Custom Token Length

You can specify a custom token length using the URL query parameter:

http://localhost:8080/?length=64

Replace "64" with your desired token length.

⚙️ How It Works

1. The Bottle framework handles incoming HTTP requests.
2. The application reads the requested token length from the URL.
3. Python's "secrets.token_urlsafe()" generates a cryptographically secure random token.
4. The generated token is displayed on the web page.
5. Users can copy the generated token using the clipboard functionality.

🎯 Project Purpose

This project demonstrates practical applications of Python in web development, secure random token generation, HTTP request handling, and browser-based interaction.

It is also a hands-on exercise in working with Python web frameworks and integrating backend functionality with frontend components.

👨‍💻 Author

Arman Heydarzadeh

GitHub: "@armanheydarzadeh" (https://github.com/armanheydarzadeh)

---

Developed with Python.
