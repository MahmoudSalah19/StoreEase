A simple e-commerce demo project built with **Django**.  
The project demonstrates how to create a product catalog website with pages for home, products listing, and individual product details.  

---

## Features ✨
- Home page with introduction content
- Product listing page with product details (name, description, price, stock)
- Individual product page
- Reusable base template with a navigation bar
- Static files setup (CSS styles)
- Template inheritance (`base.html`, `home.html`, `products.html`, `product.html`)

---

## Tech Stack ⚙️
- **Python 3.13+**
- **Django 5.2.5**
- HTML / CSS
- SQLite (default Django database)

---

## Installation 🚀
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/django-ecommerce-demo.git
   cd django-ecommerce-demo
Create and activate a virtual environment:

bash
Copy
Edit
python -m venv env
source env/bin/activate   # On Linux/Mac
env\Scripts\activate      # On Windows
Install dependencies:

bash
Copy
Edit
pip install -r requirements.txt
Apply migrations:

bash
Copy
Edit
python manage.py migrate
Run the development server:

bash
Copy
Edit
python manage.py runserver
Open your browser at:

cpp
Copy
Edit
http://127.0.0.1:8000/
Project Structure 📂
arduino
Copy
Edit
PROJECT/
│
├── APP/
│   ├── migrations/
│   ├── templates/
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── products.html
│   │   └── product.html
│   ├── static/
│   │   └── css/style.css
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── PROJECT/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── manage.py
└── requirements.txt
Future Improvements 🛠️
Add authentication (sign up / login)

Add shopping cart functionality

Add product categories

Integrate a payment gateway

License 📄
This project is open-source and available under the MIT License.
Copy
Edit
