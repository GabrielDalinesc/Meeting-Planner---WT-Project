# Meeting Room Booking System

A comprehensive Django-based web application for managing meeting room bookings within an organization. The system provides real-time availability checking, conflict prevention, and administrative controls for managing rooms and users.

## Features

### User Features
- **Authentication**: Secure login and registration system
- **Booking Dashboard**: Visual calendar displaying all rooms and their current bookings
- **Room Search & Filter**: Find rooms by capacity and available equipment
- **Create Bookings**: Intuitive form to select room, date, time, and meeting purpose
- **Conflict Checking**: Real-time validation to prevent double-booking
- **My Bookings**: Personal dashboard to view, edit, and cancel bookings
- **Profile Management**: View and manage personal profile information

### Administrator Features
- **User Management**: View list of all users and their information
- **Room Management (CRUD)**: Create, edit, and delete meeting rooms
- **Equipment Management**: Manage room equipment inventory
- **Full Booking Oversight**: View and delete any booking in the system
- **Admin Dashboard**: Overview of system statistics and quick actions

## Technology Stack

- **Backend**: Django 6.0
- **Database**: SQLite (configurable)
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **CSS Framework**: Bootstrap 5.3
- **Icons**: Font Awesome 6.4
- **Python Version**: 3.8+

## Project Structure

```
meeting_planner/
├── manage.py                   # Django management script
├── db.sqlite3                  # SQLite database
├── meeting_planner/            # Main project settings
│   ├── __init__.py
│   ├── settings.py            # Project settings
│   ├── urls.py                # URL routing
│   ├── asgi.py               # ASGI configuration
│   └── wsgi.py               # WSGI configuration
├── users/                      # User authentication app
│   ├── models.py             # UserProfile model
│   ├── views.py              # Authentication views
│   ├── forms.py              # Login/Register forms
│   ├── urls.py               # User URLs
│   └── admin.py              # Admin configuration
├── rooms/                      # Room management app
│   ├── models.py             # Room, Equipment models
│   ├── views.py              # Room views
│   ├── forms.py              # Room forms
│   ├── urls.py               # Room URLs
│   └── admin.py              # Admin configuration
├── bookings/                   # Booking management app
│   ├── models.py             # Booking model with conflict checking
│   ├── views.py              # Booking views
│   ├── forms.py              # Booking forms
│   ├── urls.py               # Booking URLs
│   └── admin.py              # Admin configuration
├── templates/                 # HTML templates
│   ├── base.html             # Base template with navigation
│   ├── users/
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── profile.html
│   │   └── admin_users_list.html
│   ├── rooms/
│   │   ├── room_list.html
│   │   ├── room_detail.html
│   │   ├── admin_room_list.html
│   │   └── admin_room_form.html
│   └── bookings/
│       ├── dashboard.html
│       ├── create_booking.html
│       ├── edit_booking.html
│       ├── my_bookings.html
│       └── admin_bookings.html
└── static/                     # Static files
    ├── css/
    │   └── style.css          # Custom styles
    └── js/
        └── main.js            # JavaScript functionality
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone/Setup the Project
```bash
cd meeting_planner
```

### Step 2: Create Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
source venv/Scripts/activate  # On Windows
```

### Step 3: Install Dependencies
```bash
pip install django
```

### Step 4: Apply Migrations
```bash
cd meeting_planner
python manage.py migrate
```

### Step 5: Create Superuser (Admin)
```bash
python manage.py createsuperuser
```

Or use the quick setup command:
```bash
python manage.py shell
>>> from django.contrib.auth import get_user_model
>>> User = get_user_model()
>>> admin = User.objects.create_superuser('admin', 'admin@example.com', 'password123')
>>> admin.profile.is_admin = True
>>> admin.profile.save()
```

### Step 6: Run Development Server
```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000`

## Usage

### For Users

1. **Register/Login**
   - Go to the registration page to create a new account
   - Fill in your details (username, email, password, department)
   - Login with your credentials

2. **Browse Rooms**
   - Navigate to "Rooms" section
   - Filter by capacity and equipment
   - View room details including equipment and upcoming bookings

3. **Create Booking**
   - Click "Book Room"
   - Select room, date, time, and meeting purpose
   - System automatically checks for conflicts
   - Booking is confirmed if no conflicts exist

4. **Manage Bookings**
   - View all your bookings in "My Bookings"
   - Edit booking details
   - Cancel bookings (status changes to cancelled)
   - Filter bookings by period and room

5. **View Profile**
   - Check your profile information
   - See booking statistics

### For Administrators

1. **Access Admin Panel**
   - Admin users see additional menu options
   - Dashboard shows admin section with quick access

2. **Manage Rooms**
   - Create new rooms with capacity and equipment
   - Edit room details
   - Delete rooms (if not booked)
   - Assign equipment to rooms

3. **Manage Equipment**
   - Add new equipment types
   - Update equipment descriptions
   - Remove equipment (if not assigned to rooms)

4. **View All Bookings**
   - Access complete booking list
   - Delete bookings to resolve conflicts
   - Filter by status, date, or room

5. **Manage Users**
   - View all registered users
   - Check user roles and departments
   - Manage user permissions (via Django admin)

## Key Functionality

### Conflict Checking Algorithm

The system prevents double-booking using a time-range comparison algorithm:

```python
# Check if requested time slot (start_time to end_time) conflicts with existing booking
conflicting = (not (requested_end <= existing_start or requested_start >= existing_end))
```

If a conflict is detected, users are notified with details of the conflicting booking.

### User Roles

- **Regular User**: Can book rooms, view own bookings, browse available rooms
- **Administrator**: Full control over rooms, bookings, equipment, and user management

## API Endpoints

### Authentication
- `GET/POST /auth/register/` - User registration
- `GET/POST /auth/login/` - User login
- `POST /auth/logout/` - User logout
- `GET /auth/profile/` - View user profile

### Bookings
- `GET /` - Dashboard (view all rooms and upcoming bookings)
- `GET/POST /booking/create/` - Create new booking
- `GET /my-bookings/` - View user's bookings
- `GET/POST /booking/<id>/edit/` - Edit booking
- `POST /booking/<id>/cancel/` - Cancel booking
- `GET /admin/bookings/` - View all bookings (admin)
- `POST /admin/booking/<id>/delete/` - Delete booking (admin)

### Rooms
- `GET /rooms/` - List all rooms with filters
- `GET /rooms/<id>/` - View room details
- `GET /rooms/admin/rooms/` - Manage rooms (admin)
- `GET/POST /rooms/admin/rooms/create/` - Create room (admin)
- `GET/POST /rooms/admin/rooms/<id>/edit/` - Edit room (admin)
- `POST /rooms/admin/rooms/<id>/delete/` - Delete room (admin)

### Users
- `GET /auth/admin/users/` - List all users (admin)

## Models

### User Profile
```python
UserProfile:
  - user (OneToOne with User)
  - is_admin (Boolean)
  - department (CharField)
  - phone (CharField)
  - created_at (DateTime)
```

### Room
```python
Room:
  - name (CharField)
  - capacity (IntegerField)
  - description (TextField)
  - equipment (ManyToMany with Equipment)
  - location (CharField)
  - created_at (DateTime)
  - updated_at (DateTime)
```

### Equipment
```python
Equipment:
  - name (CharField, unique)
  - description (TextField)
```

### Booking
```python
Booking:
  - room (ForeignKey to Room)
  - user (ForeignKey to User)
  - purpose (CharField)
  - date (DateField)
  - start_time (TimeField)
  - end_time (TimeField)
  - status (CharField: 'confirmed' or 'cancelled')
  - created_at (DateTime)
  - updated_at (DateTime)
```

## Security Features

- User authentication with Django's built-in auth system
- Password hashing and validation
- CSRF protection on all forms
- Login required for booking access
- Admin checks for administrative functions
- Conflict checking to prevent double-booking
- Unique together constraints on bookings

## Form Validation

- **Login Form**: Validates username and password
- **Registration Form**: Validates email uniqueness, password strength, matching passwords
- **Booking Form**: 
  - Validates end_time > start_time
  - Prevents booking past dates
  - Checks for conflicts with existing bookings
- **Room Form**: Validates required fields and capacity choices

## JavaScript Features

- Real-time form validation
- Time slot conflict checking
- Keyboard shortcuts (Alt+B for booking, Alt+R for rooms)
- Auto-dismiss alerts
- Date picker minimum date validation
- Bootstrap component initialization
- Local storage for form auto-save

## Styling

- Custom CSS variables for consistent theming
- Bootstrap 5 utilities for responsive design
- Card-based layout for consistency
- Smooth transitions and hover effects
- Color-coded status badges
- Equipment badges with visual hierarchy

## Error Handling

- Try-catch blocks for critical operations
- Validation errors displayed to users
- Conflict warnings with booking details
- 404 page for non-existent resources
- Permission checks for admin functions

## Testing

To test the application:

1. Create test user account
2. Create sample rooms with equipment
3. Test booking creation with various times
4. Attempt to create conflicting bookings
5. Test edit and cancel functionality
6. Test admin functions with superuser account

## Admin Panel

Access Django admin at `http://localhost:8000/admin/`

Admin credentials:
- Username: `admin`
- Password: `admin123`

## Troubleshooting

### Static Files Not Loading
```bash
python manage.py collectstatic
```

### Database Issues
```bash
python manage.py migrate
python manage.py makemigrations
```

### Port Already in Use
```bash
python manage.py runserver 8001
```

## Future Enhancements

- Email notifications for booking confirmations
- Calendar view with drag-and-drop booking
- Room availability heatmap
- Export bookings to CSV/PDF
- Meeting room video conferencing integration
- Mobile app version
- Recurring bookings
- Room capacity warnings
- Booking history and analytics

## License

This project is created for educational purposes.

## Support

For issues or questions, contact the development team.

---

**Created**: January 2026
**Version**: 1.0.0
**Status**: Ready for Production
