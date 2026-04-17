# 💰 Expense Tracker Application

A modern web-based expense tracking application built with Flask and SQLite. Manage your expenses efficiently with user authentication, dashboard, and CRUD operations.

## Features

✨ **User Authentication**
- User registration with email validation
- Secure login/logout functionality
- Password hashing for security

📊 **Dashboard**
- View all your expenses in an organized table
- Display total amount spent
- Real-time expense tracking

➕ **Add Expenses**
- Add new expenses with title, amount, category, and description
- Multiple expense categories (Food, Transportation, Entertainment, etc.)
- Date and time tracking

✏️ **Edit Expenses**
- Modify existing expenses
- Update all expense details

🗑️ **Delete Expenses**
- Remove expenses with confirmation
- Quick deletion from dashboard

🎨 **Modern UI/UX**
- Beautiful gradient design
- Responsive layout (works on desktop, tablet, mobile)
- User-friendly interface with emoji icons
- Dark navigation bar with modern styling

📦 **Database**
- SQLite database for data persistence
- User-expense relationship management

---

## Installation & Setup

### 1. Navigate to the Flask directory
```bash
cd c:\Users\SANJANA.H\Downloads\training\flask
```

### 2. Create a Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# For Windows PowerShell:
.\venv\Scripts\Activate.ps1
# For Windows Command Prompt:
venv\Scripts\activate.bat
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python app.py
```

### 5. Open in Browser
```
http://127.0.0.1:5000
```

---

## How to Use

### Register
1. Click on "Register here" link on the login page
2. Enter username, email, and password
3. Confirm your password
4. Click "Create Account"

### Login
1. Enter your username and password
2. Click "Sign In"

### Add Expense
1. Click the "+ Add Expense" button on the dashboard
2. Fill in the expense details:
   - **Title**: Name of the expense (required)
   - **Amount**: The amount spent (required)
   - **Category**: Choose from dropdown (required)
   - **Description**: Additional details (optional)
3. Click "Add Expense"

### Edit Expense
1. On the dashboard, click the "✏️ Edit" button next to any expense
2. Modify the details you want to change
3. Click "Update Expense"

### Delete Expense
1. On the dashboard, click the "🗑️ Delete" button next to any expense
2. Confirm the deletion when prompted

### Logout
1. Click the "Logout" button in the navigation bar

---

## Project Structure

```
flask/
├── app.py                  # Main Flask application & routes
├── requirements.txt        # Python dependencies
├── templates/              # HTML templates
│   ├── register.html      # Registration page
│   ├── login.html         # Login page
│   ├── dashboard.html     # Main dashboard with expense list
│   ├── add_expense.html   # Add new expense form
│   └── edit_expense.html  # Edit expense form
├── static/
│   └── style.css          # Styling
└── expense_tracker.db     # SQLite database (created on first run)
```

---

## Database Schema

### User Table
- `id`: Primary key
- `username`: Unique username
- `email`: Unique email
- `password`: Hashed password

### Expense Table
- `id`: Primary key
- `title`: Expense title
- `amount`: Expense amount
- `category`: Expense category
- `date`: Date and time of expense
- `description`: Additional details
- `user_id`: Foreign key (references User)

---

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Database**: SQLite
- **ORM**: SQLAlchemy
- **Frontend**: HTML5, CSS3
- **Security**: Werkzeug password hashing

---

## Features Breakdown

### 3 Main Buttons (As Requested)
1. **➕ Add Expense** - Create new expense records
2. **✏️ Edit** - Modify existing expenses
3. **🗑️ Delete** - Remove expenses from the tracker

---

## Security Features

- Password hashing using Werkzeug
- User session management
- Authorization checks for expense operations
- CSRF protection through Flask sessions
- Input validation on all forms

---

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, modify `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5001)  # Change 5000 to 5001
```

### Database Issues
Delete `expense_tracker.db` file if you need to reset the database. It will be recreated on next run.

### Module Not Found
Make sure virtual environment is activated and all dependencies are installed:
```bash
pip install -r requirements.txt
```

---

## Future Enhancements

- 📈 Analytics and charts
- 🔍 Search and filter expenses
- 📥 Import/Export data
- 📧 Email notifications
- 🌙 Dark mode
- 👥 Budget management
- 📊 Expense reports

---

## License

This project is open source and available for personal use.

---

## Support

For any issues or questions, feel free to ask!

Happy Tracking! 💰
