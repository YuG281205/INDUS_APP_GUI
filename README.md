# INDUS APP GUI

A comprehensive Python-based GUI application designed for educational institutions to manage student and teacher interactions with dedicated dashboards for different user roles.

## 📋 Project Overview

INDUS APP GUI is an educational management system with a user-friendly graphical interface built using Python. It provides separate portals for students and teachers with distinct functionalities and access controls.

### Key Features

- **User Authentication System**: Secure login for students and teachers
- **Role-Based Dashboards**: 
  - Student Portal: View assignments, submit work, track progress
  - Teacher Portal: Manage courses, upload materials, create assignments
- **Learning Management**: Organize learning resources and materials
- **Database Integration**: SQL-based backend for data persistence
- **Intuitive GUI**: Easy-to-use graphical interface for seamless interaction

## 🗂️ Project Structure

```
INDUS_APP_GUI/
├── FOR_LOGIN/                  # Login module and authentication
├── AFTER_LOGIN_STUDENT/        # Student dashboard and features
├── AFTER_LOGIN_TEACHER/        # Teacher dashboard and features
├── Learn/                      # Learning materials and resources
├── SQL/                        # Database schemas and queries
├── images/                     # UI images and assets
├── README.md                   # Project documentation
├── LICENSE                     # License information
└── requirements.txt            # Python dependencies
```

## 🚀 Getting Started

### Prerequisites

- **Python 3.7+** installed on your system
- **pip** (Python package manager)
- **SQLite** or **MySQL** (depending on configuration)

### Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/YuG281205/INDUS_APP_GUI.git
   cd INDUS_APP_GUI
   ```

2. **Create a Virtual Environment** (Recommended)
   ```bash
   python -m venv venv
   ```

3. **Activate the Virtual Environment**
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **macOS/Linux:**
     ```bash
     source venv/bin/activate
     ```

4. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Application**
   ```bash
   python main.py
   ```

## 📚 Module Description

### FOR_LOGIN
Contains authentication and login functionality:
- User credential verification
- Session management
- Role-based access control

### AFTER_LOGIN_STUDENT
Student dashboard features:
- View assignments and deadlines
- Submit assignments
- Track academic progress
- Access learning materials

### AFTER_LOGIN_TEACHER
Teacher dashboard features:
- Create and manage assignments
- Upload course materials
- View student submissions
- Grade and provide feedback

### Learn
Learning resources module:
- Organized course materials
- Study guides
- Tutorial resources

### SQL
Database-related files:
- Database schema definitions
- SQL queries
- Data initialization scripts

## 💻 System Requirements

| Requirement | Details |
|-------------|---------|
| **OS** | Windows, macOS, or Linux |
| **Python** | 3.7 or higher |
| **RAM** | Minimum 2GB |
| **Storage** | At least 500MB free space |
| **Database** | SQLite (built-in) or MySQL |

## 🔧 Configuration

1. Update database connection details in the configuration files
2. Set up the database schema using SQL scripts in the `SQL/` folder
3. Configure paths for storing user uploads and materials

## 📝 Usage

### For Students:
1. Launch the application
2. Log in with your student credentials
3. Navigate the dashboard to:
   - View assigned tasks
   - Submit assignments
   - Check grades and feedback

### For Teachers:
1. Launch the application
2. Log in with your teacher credentials
3. Access the teacher portal to:
   - Create new assignments
   - Upload learning materials
   - Review student submissions
   - Provide grades and feedback

## 🐛 Troubleshooting

### Common Issues:

**Issue**: Application won't start
- **Solution**: Ensure all dependencies are installed: `pip install -r requirements.txt`

**Issue**: Database connection error
- **Solution**: Verify database credentials and ensure the database server is running

**Issue**: Module import errors
- **Solution**: Confirm you're using Python 3.7+ and all packages from requirements.txt are installed

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

- **YuG281205** - Project creator and maintainer

## 📞 Support & Contact

For issues, bug reports, or feature requests, please use the [Issues](https://github.com/YuG281205/INDUS_APP_GUI/issues) section on GitHub.

## 📚 Additional Resources

- [Python Documentation](https://docs.python.org/)
- [Tkinter GUI Documentation](https://docs.python.org/3/library/tkinter.html)
- [SQLite Documentation](https://www.sqlite.org/docs.html)

---

**Last Updated**: July 2026

**Status**: Active Development ✅

Happy Learning! 🎓
