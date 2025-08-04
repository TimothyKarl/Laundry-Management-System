from tkinter import *
from tkinter import ttk, messagebox
import csv
from datetime import datetime
import os
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from collections import defaultdict
os.makedirs("LAUNDRY", exist_ok=True)


adminLogins = {"admin1":"321",
               "admin2":"321"}

logins = {"timothy":"123",
          "worker1":"123",
          "1":"1"}
login_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
currentUser = None
currentLoginTime = None

def log_customer_entry(laundry_type, rate_per_kilo, weight, total, username):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file_exists = os.path.isfile("LAUNDRY/customer_log.csv")

    with open("LAUNDRY/customer_log.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Name", "Type", "Rate per Kilo", "Weight (kg)", "Total Price", "Timestamp", "Status"])
        writer.writerow([username, laundry_type, rate_per_kilo, weight, total, timestamp, "Received"])

def csvLogins(username, login_time, logoutTime="N/A"):
    file_path = "LAUNDRY/user_logins.csv"
    file_exists = os.path.isfile(file_path)

    with open(file_path, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Username", "Login Time", "Logout Time"])
        writer.writerow([username, login_time, logoutTime])

def center_window(window, width, height):
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = int((screen_width - width) / 2)
    y = int((screen_height - height) / 2)
    window.geometry(f"{width}x{height}+{x}+{y}")

def update_clock(label):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    label.config(text=now)
    label.after(1000, update_clock, label)  # update every 1000 ms = 1 second

def confirmLogin():
    global currentUser,currentLoginTime
    username = loginEntry.get()
    password = passwordEntry.get()
    if username in logins and logins[username] == password:
        currentUser = username
        currentLoginTime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        csvLogins(currentUser, currentLoginTime)
        loginWindow.withdraw()
        open_dashboard(username)
    elif username in adminLogins and adminLogins[username] == password:
        currentUser = username
        currentLoginTime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        csvLogins(currentUser, currentLoginTime)
        loginWindow.withdraw()
        adminDashboard(username)
    else:
        messagebox.showerror("Error", "Invalid Login Info, Please Try Again")

def receiveLaundry(dashboardWindow):
    global receiveWindow
    dashboardWindow.withdraw()
    receiveWindow = Toplevel()
    center_window(receiveWindow,1280,960)

    Button(receiveWindow, text="Back to Dashboard",bg="#090943",
           fg="#9089EF",font=("Arial",16),
            relief=FLAT,bd=5, command=lambda: backToDashboard(dashboardWindow)).pack()

    receiveWindow.title("Receive Laundry Window")
    receiveWindow.config(bg="#45698C")

    label1 = Label(receiveWindow,text="Laundry Management System",
                font=("Arial",35),
                bg="#888C8D",
                fg="#09004C",
                relief=RAISED,bd=5)
    label1.pack(pady=5)

    infoFrame = Frame(receiveWindow, bg="#45698C")
    infoFrame.place(relx=1.0, rely=0.0, anchor='ne', x=0, y=30)

    customerNameLabel = Label(infoFrame,
                        text="Customer Name:",
                        bg="#08102F", 
                        fg="#FFFFFF",
                        font=("Georgia", 12))
    customerNameLabel.pack()
    customerNameEntry = Entry(infoFrame, 
                   bg="#9CC7E3", 
                   fg="#000000", 
                   font=("Georgia",15), 
                   width=20, 
                   relief=RAISED, 
                   bd=5)
    customerNameEntry.pack(pady=5)

    # Password label and entry
    contactNumberLabel = Label(infoFrame, 
                       text="Contact Info:", 
                       bg="#08102F", 
                       fg="#FFFFFF", 
                       font=("Georgia",12))
    contactNumberLabel.pack()
    contactNumberEntry = Entry(infoFrame,
                      bg="#9CC7E3",
                      fg="#000000",
                      font=("Georgia",15), 
                      width=20, 
                      relief=RAISED, 
                      bd=5, 
                      )
    contactNumberEntry.pack(pady=5)

    prices = (
    "Prices:\n"
    "• Regular Clothes : 40/kg\n"
    "• Kid Clothes : 45/kg\n"
    "• Jeans/Jackets : 50/kg\n"
    "• Towels/Bedsheets/Curtains : 60/kg\n"
    "• Pillows/Comforters : 80/kg")

    label2 = Label(receiveWindow,
               text=prices,
               font=("Arial", 15),
               bg="#3A2956",
               fg="#ACC9EE",
               relief=RAISED,
               bd=15,
               justify=LEFT,
               anchor='w',
               padx=20,
               pady=20,
               width=20,  # character width
               height=5,  # line height
               wraplength=500)  # pixels, forces text to wrap
    label2.pack(padx=30, pady=20, anchor='nw')

    customer_laundry = []

    def proceedSummary():
        if not customer_laundry:
            messagebox.showwarning("No Items", "No laundry items have been added.")
            return     

        name = customerNameEntry.get()
        contact = contactNumberEntry.get()

        if not name or not contact:
            messagebox.showwarning("Missing Info", "Please enter customer name and contact info.")
            return
        
        total = sum(item["Total"] for item in customer_laundry)
        receipt = f"Customer: {name}\nContact: {contact}\n\nItems:\n"
        for item in customer_laundry:
            receipt += (f"{item['Type']} - {item['Quantity']}kg x ₱{item['Price']}/kg = ₱{item['Total']:.2f}\n")

        receipt += f"\nTOTAL: ₱{total:.2f}"

        # Show receipt
        messagebox.showinfo("Receipt", receipt)

        for item in customer_laundry:
            log_customer_entry(
                laundry_type=item["Type"],
                rate_per_kilo=item["Price"],
                weight=item["Quantity"],
                total=item["Total"],
                username=name
            )

              

    #Radiobuttons
    def addLaundry():
        try:
            typeIndex = r.get()
            laundryTypes = list(radioOptions.keys())
            price = list(radioOptions.values())

            selectedType = laundryTypes[typeIndex]
            perKilo = price[typeIndex]
            
            # Check if quantity is empty or invalid
            quantity_text = quantity.get().strip()
            if not quantity_text:
                messagebox.showwarning("Invalid Input", "Please enter a quantity.")
                return
            
            kilo = float(quantity_text)
            if kilo <= 0:
                messagebox.showwarning("Invalid Input", "Quantity must be greater than 0.")
                return

            cost = perKilo * kilo
            item = {
                "Type": selectedType,
                "Price": perKilo,
                "Quantity": kilo,
                "Total":cost
            }
            customer_laundry.append(item)
            items_listbox.insert(END,f"{selectedType} - {kilo}kg - ₱{cost:.2f}")
            quantity.delete(0, END)
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number for quantity.")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")


    r = IntVar()
    radioFrame = Frame(receiveWindow,bg="#45698C")
    radioFrame.pack(expand=True, fill=BOTH)
    radioOptions = {
        "Regular Clothes": 40,
        "Kid's Clothes": 45,
        "Jeans/Jacket": 50,
        "Towels/Bedsheets/Curtains": 60,
        "Pillows/Comforters": 80    
        }
    
    for index, (desc, price) in enumerate(radioOptions.items()):
        radiobutton = Radiobutton(radioFrame,
                                  text = f"{desc} : {price}/kg",
                                  variable=r,
                                  value=index,
                                  padx=25,
                                  font=("Impact",16),
                                  relief=RAISED,bd=10,
                                  bg="#7493B2",
                                  fg="#221D3C"                                 )
        radiobutton.pack(anchor=CENTER, pady=5)

    #Entry Widget
    quantityLabel = Label(radioFrame, text="Quantity (kg):",
                      font=("Georgia",24),
                      bg="#6E6492",
                      fg="#D9D4FE",
                      relief=RAISED, bd=5)
    quantityLabel.pack(pady=(15,5))  # spacing from the last radio

    def validate_quantity(new_value):
        if new_value == "":
            return True
        try:
            float(new_value)
            return True
        except ValueError:
            return False
    
    vcmd = receiveWindow.register(validate_quantity)

    quantity = Entry(radioFrame,
                 bg="#9CC7E3", 
                 fg="#000000", 
                 font=("Georgia",14), 
                 width=7, 
                 relief=RAISED, 
                 bd=10,
                 validate="key",
                 validatecommand=(vcmd, "%P"))
    quantity.pack(pady=(0,10))

    addButton = Button(radioFrame, text="Add",
                      font=("Georgia",15),
                      bg="#120F1E",
                      fg="#8F85D8",
                      relief=RAISED, bd=3,
                      command=addLaundry)
    addButton.pack(pady=(15,5))

    items_listbox = Listbox(radioFrame, font=("Georgia", 12), width=50)
    items_listbox.pack(pady=(10, 0))

    proceedButton = Button(receiveWindow, text="Proceed",
                           font=("Georgia", 15),
                           bg="#88D8A7",
                           fg="#0B342E",
                           relief=RAISED, bd=5,
                           command=proceedSummary)
    proceedButton.place(relx=1.0, rely=1.0, anchor='se', x=-30, y=-30)  # 30px from bottom-right corner

def backToDashboard(parentWindow):
    global receiveWindow
    if 'receiveWindow' in globals() and receiveWindow.winfo_exists():
        receiveWindow.destroy()
    parentWindow.deiconify()

def backToCustomerLogDashboard(parentWindow):
    global customerLogWindow
    if 'customerLogWindow' in globals() and customerLogWindow.winfo_exists():
        customerLogWindow.destroy()
    parentWindow.deiconify()

def updateStatus():
    statusWindow = Toplevel()
    statusWindow.title("Update Laundry Status")
    statusWindow.geometry("800x600")

    tree = ttk.Treeview(statusWindow, columns=("Name", "Type", "Rate", "Weight", "Total", "Status"), show="headings")
    tree.heading("Name", text="Name")
    tree.heading("Type", text="Type")
    tree.heading("Rate", text="Rate")
    tree.heading("Weight", text="Weight")
    tree.heading("Total", text="Total")
    tree.heading("Status", text="Status")
    tree.pack(fill=BOTH, expand=True)

    # Load CSV and insert rows into treeview
    rows = []
    try:
        with open("LAUNDRY/customer_log.csv", newline="") as f:
            reader = csv.reader(f)
            headers = next(reader)  # Skip header
            for row in reader:
                tree.insert("", END, values=row)
                rows.append(row)
    except FileNotFoundError:
        messagebox.showerror("Error", "Customer log file not found.")
        statusWindow.destroy()
        return

    # Dropdown for status update
    status_var = StringVar()
    status_combo = ttk.Combobox(statusWindow, textvariable=status_var)
    status_combo['values'] = ("Received", "To be Claimed", "Claimed")
    status_combo.pack(pady=5)

    def update_selected_status():
        selected = tree.selection()
        if selected:
            index = tree.index(selected[0])
            new_status = status_var.get()
            if new_status:
                rows[index][-1] = new_status  # Update the last column
                tree.item(selected[0], values=rows[index])
                # Rewrite the CSV
                with open("LAUNDRY/customer_log.csv", "w", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(headers)
                    writer.writerows(rows)

    update_button = Button(statusWindow, text="Update Status", command=update_selected_status)
    update_button.pack(pady=10)

def customerLog(dashboardWindow):
    global customerLogWindow,listbox
    dashboardWindow.withdraw()
    customerLogWindow = Toplevel()
    center_window(customerLogWindow,1280,960)
    customerLogWindow.title("Customer Log")
    customerLogWindow.config(bg="#45698C")

    Button(customerLogWindow, text="Back to Dashboard",bg="#090943",
           fg="#9089EF",font=("Arial",16),
            relief=FLAT,bd=5, command=lambda: backToCustomerLogDashboard(dashboardWindow)).pack()

    label1 = Label(customerLogWindow,text="Laundry Management System",
                font=("Arial",35),
                bg="#888C8D",
                fg="#09004C",
                relief=RAISED,bd=5)
    label1.pack(pady=5)

    scrollbar = Scrollbar(customerLogWindow)
    scrollbar.pack(side=RIGHT, fill=Y)

    listbox = Listbox(customerLogWindow, width=100,height=509,
                      relief=RIDGE,bd=10,
                      bg="#262843",
                      fg="#D4D4FF",
                      yscrollcommand=scrollbar.set,
                      font=("Courier",18))
    listbox.pack(padx=10, pady=10,
                      fill=BOTH,
                      expand=True)
    scrollbar.config(command=listbox.yview)

    try:
        with open("LAUNDRY/customer_log.csv", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                listbox.insert(END, " | ".join(row))
    except FileNotFoundError:
        listbox.insert(END, "No customer log found.")

def logout():
    global currentUser, currentLoginTime, adminDashboardWindow, dashboardWindow
    logoutTime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    csvLogins(currentUser, currentLoginTime, logoutTime)

    try:
        if currentUser in adminLogins:
            if 'adminDashboardWindow' in globals() and adminDashboardWindow.winfo_exists():
                adminDashboardWindow.destroy()
        else:
            if 'dashboardWindow' in globals() and dashboardWindow.winfo_exists():
                dashboardWindow.destroy()
    except:
        pass  # Window might already be destroyed
    
    loginWindow.deiconify()

def open_dashboard(username):
    global dashboardWindow
    dashboardWindow = Toplevel()
    center_window(dashboardWindow, 1280, 960)
    dashboardWindow.title("User Dashboard")
    dashboardWindow.config(bg="#45698C")
    label1 = Label(dashboardWindow,text="Laundry Management System",
                font=("Arial",35),
                bg="#888C8D",
                fg="#09004C",
                relief=RAISED,bd=5)
    label1.pack(pady=5)

    greeting = Label(dashboardWindow,text=f"Hi, {username}!",font=("Georgia",20),bg="#2D2046", fg="#BAD8FF",relief=RIDGE,bd=10)
    greeting.place(relx=1.0, rely=0.0, anchor='ne', x=-20, y=20)  # 20px from top-right corner
    
    buttonFrame = Frame(dashboardWindow,bg="#45698C")
    buttonFrame.pack(expand=True)  # This centers the frame vertically and horizontally

    receiveButton = Button(buttonFrame, text="Receive Laundry", bg="#9BB0D6", fg="#121212", font=("Georgia",20), command=lambda: receiveLaundry(dashboardWindow))
    receiveButton.pack(pady=5,fill='x')

    updateButton = Button(buttonFrame,text="Update Status",bg="#9BB0D6",fg="#121212",font=("Georgia",20),command=updateStatus)
    updateButton.pack(pady=5,fill='x')

    cLogButton = Button(buttonFrame,text="Customer Log",bg="#9BB0D6",fg="#121212",font=("Georgia",20),command=lambda : customerLog(dashboardWindow))
    cLogButton.pack(pady=5,fill='x')

    logoutButton = Button(buttonFrame,text="Logout",bg="#9BB0D6",fg="#121212",font=("Georgia",20),command=logout)
    logoutButton.pack(pady=5,fill='x')

    clock_label = Label(dashboardWindow, font=("Arial", 16), bg="#161B20", fg="white")
    clock_label.place(relx=0.0, rely=1.0, anchor='sw', x=20, y=-20)  # 20px from bottom-left
    update_clock(clock_label)

def viewUserLogs(adminDashboardWindow):
    logWindow = Toplevel()
    center_window(logWindow, 1000, 600)
    logWindow.title("User Login Logs")
    logWindow.config(bg="#45698C")

    label = Label(logWindow, text="User Login Logs", font=("Arial", 25), bg="#888C8D", fg="#09004C", relief=RAISED, bd=5)
    label.pack(pady=10)

    scrollbar = Scrollbar(logWindow)
    scrollbar.pack(side=RIGHT, fill=Y)

    log_listbox = Listbox(logWindow, width=100, height=30, bg="#262843", fg="#D4D4FF", font=("Courier", 14),
                          yscrollcommand=scrollbar.set)
    log_listbox.pack(padx=10, pady=10, fill=BOTH, expand=True)
    scrollbar.config(command=log_listbox.yview)

    try:
        with open("LAUNDRY/user_logins.csv", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            for row in reader:
                log_listbox.insert(END, " | ".join(row))
    except FileNotFoundError:
        log_listbox.insert(END, "No user log file found.")

def viewPieChartByLaundryType():
    pieWindow = Toplevel()
    center_window(pieWindow, 1000, 600)
    pieWindow.title("Sales by Laundry Type")
    pieWindow.config(bg="#45698C")

    label = Label(pieWindow, text="Sales by Laundry Type", font=("Arial", 25),
                  bg="#888C8D", fg="#09004C", relief=RAISED, bd=5)
    label.pack(pady=10)

    sales_by_type = defaultdict(float)

    try:
        with open("LAUNDRY/customer_log.csv", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                sales_by_type[row["Type"]] += float(row["Total Price"])
    except Exception as e:
        messagebox.showerror("Error", f"Error reading sales data: {e}")
        return

    labels = list(sales_by_type.keys())
    sizes = list(sales_by_type.values())

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=140, colors=plt.cm.Pastel1.colors)
    ax.axis("equal")

    canvas = FigureCanvasTkAgg(fig, master=pieWindow)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=BOTH, expand=True)


def viewMonthlySales():
    from datetime import datetime
    monthlyWindow = Toplevel()
    center_window(monthlyWindow, 1000, 600)
    monthlyWindow.title("Monthly Sales")
    monthlyWindow.config(bg="#45698C")

    label = Label(monthlyWindow, text="Monthly Sales (₱)", font=("Arial", 25),
                  bg="#888C8D", fg="#09004C", relief=RAISED, bd=5)
    label.pack(pady=10)

    monthly_sales = defaultdict(float)

    try:
        with open("LAUNDRY/customer_log.csv", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                date_str = row["Timestamp"]
                dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
                month = dt.strftime("%Y-%m")  # e.g., "2025-08"
                monthly_sales[month] += float(row["Total Price"])
    except Exception as e:
        messagebox.showerror("Error", f"Error reading sales data: {e}")
        return

    sorted_months = sorted(monthly_sales.keys())
    totals = [monthly_sales[month] for month in sorted_months]

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(sorted_months, totals, color="#A2C2F2")
    ax.set_title("Monthly Sales Summary")
    ax.set_xlabel("Month")
    ax.set_ylabel("Total Sales (₱)")
    ax.tick_params(axis='x', rotation=45)

    canvas = FigureCanvasTkAgg(fig, master=monthlyWindow)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=BOTH, expand=True)



def viewSalesChart():
    chartWindow = Toplevel()
    center_window(chartWindow, 1000, 600)
    chartWindow.title("Sales Chart")
    chartWindow.config(bg="#45698C")

    label = Label(chartWindow, text="Total Sales by Day", font=("Arial", 25), bg="#888C8D", fg="#09004C", relief=RAISED, bd=5)
    label.pack(pady=10)

    sales_by_day = defaultdict(float)

    try:
        with open("LAUNDRY/customer_log.csv", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                date_only = row["Timestamp"].split(" ")[0]
                sales_by_day[date_only] += float(row["Total Price"])
    except Exception as e:
        messagebox.showerror("Error", f"Error reading sales data: {e}")
        return

    # Sort dates
    sorted_dates = sorted(sales_by_day)
    totals = [sales_by_day[date] for date in sorted_dates]

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(sorted_dates, totals, color="#88D8A7")
    ax.set_title("Daily Sales (₱)")
    ax.set_xlabel("Date")
    ax.set_ylabel("Total (₱)")
    ax.tick_params(axis='x', rotation=45)

    canvas = FigureCanvasTkAgg(fig, master=chartWindow)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=BOTH, expand=True)

def adminDashboard(username):
    global adminDashboardWindow
    adminDashboardWindow = Toplevel()
    center_window(adminDashboardWindow, 1280, 960)
    adminDashboardWindow.title("User Dashboard")
    adminDashboardWindow.config(bg="#45698C")
    label1 = Label(adminDashboardWindow,text="Laundry Management System",
                font=("Arial",35),
                bg="#888C8D",
                fg="#09004C",
                relief=RAISED,bd=5)
    label1.pack(pady=5)

    greeting = Label(adminDashboardWindow,text=f"Hi, {username}!",font=("Georgia",20),bg="#2D2046", fg="#BAD8FF",relief=RIDGE,bd=10)
    greeting.place(relx=1.0, rely=0.0, anchor='ne', x=-20, y=20)  # 20px from top-right corner
    
    buttonFrame = Frame(adminDashboardWindow,bg="#45698C")
    buttonFrame.pack(expand=True)  # This centers the frame vertically and horizontally

    receiveButton = Button(buttonFrame, text="Receive Laundry", bg="#9BB0D6", fg="#121212", font=("Georgia",20), command=lambda: receiveLaundry(adminDashboardWindow))
    receiveButton.pack(pady=5,fill='x')

    updateButton = Button(buttonFrame,text="Update Status",bg="#9BB0D6",fg="#121212",font=("Georgia",20),command=updateStatus)
    updateButton.pack(pady=5,fill='x')

    cLogButton = Button(buttonFrame,text="Customer Log",bg="#9BB0D6",fg="#121212",font=("Georgia",20),command=lambda : customerLog(adminDashboardWindow))
    cLogButton.pack(pady=5,fill='x')

    viewlogButton = Button(buttonFrame,text="View User Logs",bg="#9BB0D6",fg="#121212",font=("Georgia",20),command=lambda : viewUserLogs(adminDashboardWindow))
    viewlogButton.pack(pady=5,fill='x')

    salesChartButton = Button(buttonFrame,text="Daily Sales Chart",bg="#9BB0D6",fg="#121212",font=("Georgia",20),command=viewSalesChart)
    salesChartButton.pack(pady=5,fill='x')

    pieChartBtn = Button(buttonFrame, text="Pie Chart by Type", bg="#9BB0D6", fg="#121212",
                     font=("Georgia",20), command=viewPieChartByLaundryType)
    pieChartBtn.pack(pady=5, fill='x')

    monthlyBtn = Button(buttonFrame, text="Monthly Sales", bg="#9BB0D6", fg="#121212",
                    font=("Georgia",20), command=viewMonthlySales)
    monthlyBtn.pack(pady=5, fill='x')

    logoutButton = Button(buttonFrame,text="Logout",bg="#9BB0D6",fg="#121212",font=("Georgia",20),command=logout)
    logoutButton.pack(pady=5,fill='x')

    clock_label = Label(adminDashboardWindow, font=("Arial", 16), bg="#161B20", fg="white")
    clock_label.place(relx=0.0, rely=1.0, anchor='sw', x=20, y=-20)  # 20px from bottom-left
    update_clock(clock_label)

#Login WINdow
loginWindow = Tk()
center_window(loginWindow, 1280, 960)
loginWindow.title("Log In")
loginWindow.config(bg="#45698C")

#Label1
label1 = Label(loginWindow,text="Laundry Management System",
               font=("Arial",35),
               bg="#888C8D",
               fg="#09004C",
               relief=RAISED,bd=5)
label1.pack(pady=5)


#Entry Widgets
# Create a frame to hold the entries

entry_frame = Frame(loginWindow, bg="#45698C")
entry_frame.pack(expand=True)  # This centers the frame vertically and horizontally

pleaseLogin = Label(entry_frame,
                    text="Good Day! Please Login",
                    font=("Georgia",22),bg="#120218",fg="#ECD2F1",
                    relief=RIDGE,bd=5,
                    pady=10,padx=5)
pleaseLogin.pack(pady=10)

# Username label and entry
username_label = Label(entry_frame,
                        text="Username:",
                        bg="#08102F", 
                        fg="#FFFFFF",
                        font=("Georgia", 12))
username_label.pack()
loginEntry = Entry(entry_frame, 
                   bg="#9CC7E3", 
                   fg="#000000", 
                   font=("Georgia",15), 
                   width=20, 
                   relief=RAISED, 
                   bd=5)
loginEntry.pack(pady=5)

# Password label and entry
password_label = Label(entry_frame, 
                       text="Password:", 
                       bg="#08102F", 
                       fg="#FFFFFF", 
                       font=("Georgia",12))
password_label.pack()
passwordEntry = Entry(entry_frame,
                      bg="#9CC7E3",
                      fg="#000000",
                      font=("Georgia",15), 
                      width=20, 
                      relief=RAISED, 
                      bd=5, 
                      show="*")
passwordEntry.pack(pady=5)

confirmButton = Button(entry_frame,text="Confirm",bg="#9BB0D6",fg="#121212",font=("Georgia",12),command=confirmLogin)
confirmButton.pack(pady=20)

clock_label = Label(loginWindow, font=("Arial", 16), bg="#161B20", fg="white")
clock_label.place(relx=0.0, rely=1.0, anchor='sw', x=20, y=-20)  # 20px from bottom-left
update_clock(clock_label)

loginWindow.mainloop()