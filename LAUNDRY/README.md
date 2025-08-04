# Laundry Management System

A Python-based GUI application for managing laundry operations with user authentication, customer logging, and sales analytics.

## Features

- **User Authentication**: Separate login for regular users and administrators
- **Laundry Processing**: Add different types of laundry with automatic pricing
- **Status Management**: Track laundry status (Received, To be Claimed, Claimed)
- **Customer Logging**: Maintain records of all customer transactions
- **Sales Analytics**: View daily sales, monthly sales, and pie charts by laundry type
- **User Activity Logs**: Track user login/logout times (Admin only)

## Requirements

- Python 3.7 or higher
- tkinter (usually comes with Python)
- matplotlib

## Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd LAUNDRY
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python Laundry_Management_System.py
```

## Default Login Credentials

### Regular Users:
- Username: `timothy` | Password: `123`
- Username: `worker1` | Password: `123`
- Username: `1` | Password: `1`

### Administrators:
- Username: `admin1` | Password: `321`
- Username: `admin2` | Password: `321`

## Laundry Types and Pricing

- Regular Clothes: ₱40/kg
- Kid's Clothes: ₱45/kg
- Jeans/Jackets: ₱50/kg
- Towels/Bedsheets/Curtains: ₱60/kg
- Pillows/Comforters: ₱80/kg

## File Structure

```
LAUNDRY/
├── Laundry_Management_System.py  # Main application file
├── requirements.txt              # Python dependencies
├── README.md                    # This file
├── customer_log.csv             # Auto-generated customer records
└── user_logins.csv              # Auto-generated user login logs
```

## Features by User Type

### Regular Users:
- Receive Laundry
- Update Status
- View Customer Log
- Logout

### Administrators:
- All regular user features
- View User Login Logs
- Daily Sales Chart
- Pie Chart by Laundry Type
- Monthly Sales Report

## Notes

- CSV files (`customer_log.csv` and `user_logins.csv`) are automatically created when the application runs
- The application creates a real-time clock display
- All data is stored locally in CSV format
- The GUI is optimized for 1280x960 resolution

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## License

This project is open source and available under the MIT License.