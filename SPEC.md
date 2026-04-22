# Task Management System Specification

## 1. Project Overview
- **Project Name**: Task Management System
- **Type**: Django Web Application
- **Core Functionality**: A secure, user-specific task management system with CRUD operations, filtering, search, and pagination
- **Target Users**: Individual users who need to organize and track their tasks

## 2. Technology Stack
- **Framework**: Django 4.2+
- **Python**: 3.10+
- **Database**: SQLite (default, easily switchable to PostgreSQL)
- **Frontend**: HTML5, CSS3, Bootstrap 5

## 3. UI/UX Specification

### Layout Structure
- **Navbar**: Fixed top navigation with logo, nav links (Dashboard, Add Task), user menu (Profile, Logout)
- **Main Content**: Centered container with max-width 1200px
- **Footer**: Simple footer with copyright

### Visual Design
- **Color Palette**:
  - Primary: #2563eb (Blue)
  - Secondary: #64748b (Slate)
  - Success: #10b981 (Green)
  - Warning: #f59e0b (Amber)
  - Danger: #ef4444 (Red)
  - Background: #f8fafc (Light gray)
  - Card Background: #ffffff
  - Text Primary: #1e293b
  - Text Secondary: #64748b

- **Typography**:
  - Font Family: 'Inter', sans-serif
  - Headings: 700 weight
  - Body: 400 weight, 16px

- **Spacing**:
  - Section padding: 2rem
  - Card padding: 1.5rem
  - Element gaps: 1rem

- **Visual Effects**:
  - Card shadows: 0 1px 3px rgba(0,0,0,0.1)
  - Hover transitions: 0.2s ease
  - Border radius: 8px

### Components

#### Task Card (List View)
- Title with priority indicator (colored dot)
- Description preview (truncated to 100 chars)
- Status badge
- Due date with overdue indicator
- Action buttons (View, Edit, Delete)

#### Task Detail View
- Full title and description
- Metadata section (created, updated, due date)
- Status and priority display
- Edit and Delete buttons

#### Forms
- Clean form layout with floating labels
- Validation feedback
- Cancel button

#### Filter Panel
- Horizontal filter bar above task list
- Dropdown filters for Status, Priority, Due Date
- Sort dropdown
- Search input

## 4. Functionality Specification

### Authentication
- User registration with username, email, password
- Login with username/email and password
- Logout functionality
- Login required decorator for all task views
- User isolation - users only see their own tasks

### Task Model
```python
class Task(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    due_date = models.DateField(null=True, blank=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
```

### CRUD Operations
- **Create**: Form with all fields, auto-assign owner from request.user
- **Read**: List view with filtering/search, Detail view
- **Update**: Pre-filled form, only owner can access
- **Delete**: Confirmation modal, only owner can delete

### Filtering & Search
- **Status Filter**: pending, in_progress, completed
- **Priority Filter**: low, medium, high
- **Due Date Filter**: today, this_week, overdue
- **Sort**: newest (default), oldest
- **Search**: Title and description

### Query Parameters
- `/tasks/?status=pending&priority=high&sort=newest`
- `/tasks/?search=meeting`
- `/tasks/?due_date=overdue`

### Pagination
- 10 tasks per page
- Page navigation at bottom

### Access Control
- LoginRequiredMixin on all views
- Ownership check in get_object for detail/edit/delete
- Ownership filter in list view queryset

## 5. URL Structure
```
/accounts/register/ - User registration
/accounts/login/ - User login
/accounts/logout/ - User logout
/ - Redirect to /tasks/ or /accounts/login/
/tasks/ - Task list with filters/search
/tasks/create/ - Create new task
/tasks/<id>/ - Task detail view
/tasks/<id>/update/ - Update task
/tasks/<id>/delete/ - Delete task (with confirmation)
```

## 6. Acceptance Criteria

### Authentication
- [ ] User can register with username, email, password
- [ ] User can login with credentials
- [ ] User can logout
- [ ] Unauthenticated users redirected to login
- [ ] Users cannot access other users' tasks

### Task CRUD
- [ ] User can create a task with all fields
- [ ] User can view list of their tasks
- [ ] User can view task details
- [ ] User can edit their own tasks
- [ ] User can delete their own tasks

### Filtering & Search
- [ ] Filter by status works
- [ ] Filter by priority works
- [ ] Filter by due date (today/this_week/overdue) works
- [ ] Sort by newest/oldest works
- [ ] Search by title works
- [ ] Search by description works
- [ ] Combined filters work

### UI/UX
- [ ] Responsive design works on mobile
- [ ] Visual priority indicators
- [ ] Overdue tasks highlighted
- [ ] Confirmation before delete
- [ ] Pagination works
