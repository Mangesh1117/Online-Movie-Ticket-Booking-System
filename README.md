# 🎬 Online Movie Ticket Booking System

A Django web application for browsing movies and booking tickets online. Users can sign up, log in, view available movies with their fares and remaining seats, and book tickets with an automatically calculated total price.

## Features

- **Browse movies**: the home page lists all movies with fare and seat availability
- **User authentication**: sign up, log in and log out using Django's built-in auth system
- **Ticket booking**: logged-in users choose a movie, enter their name and number of tickets
- **Automatic price calculation**: total = number of tickets × fare per ticket
- **Form validation**: Django forms ensure at least 1 ticket is booked and passwords are hashed securely
- **Template inheritance**: a common base template shared by all pages, which keeps the layout consistent and avoids repeated HTML
- **Access control**: booking and movie pages are protected with `@login_required`

## Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python, Django 5.2 |
| Database | SQLite3 |
| Frontend | HTML, CSS, Django Template Language |
| Auth | `django.contrib.auth` |

## Project Structure

```
Online_Movie/
├── Online_Movie/          # Project configuration (settings, urls, wsgi)
├── myApp/                 # Main application
│   ├── models.py          # Movie model (title, fare, remaining seats)
│   ├── forms.py           # SignupForm, BookingForm
│   ├── views.py           # Home, booking, signup, movies views
│   └── urls.py
├── templates/             # Base template + app templates (inheritance)
├── static/                # CSS, JS, images
├── db.sqlite3
└── manage.py
```

## Data Model

**Movie**
- `title`: name of the movie
- `fare`: ticket price
- `remaning_seat`: number of seats available

## Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/<repo-name>.git
   cd <repo-name>
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install django
   ```

4. **Apply migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser** (to add movies from the admin panel)
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the server**
   ```bash
   python manage.py runserver
   ```

7. Open `http://127.0.0.1:8000/myApp/` in your browser.

## Usage

1. Log in to the admin panel at `/admin/` and add some movies.
2. Visit the home page to see the movie list.
3. Sign up or log in as a user.
4. Select a movie, enter your name and the number of tickets, and proceed to the payment summary.

## Future Improvements

- Reduce available seats after a successful booking
- Validate that requested tickets don't exceed remaining seats
- Store bookings in a `Booking` model with booking history per user
- Integrate a real payment gateway
- Add movie posters, show timings and seat selection

## Author
Mangesh Natkar
