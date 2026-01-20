import tkinter as tk
from tkinter import messagebox

contacts = []

def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()
    address = address_entry.get()

    if not name or not phone:
        messagebox.showwarning("Input Error", "Name and Phone are required")
        return

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    })

    clear_fields()
    refresh_list()

def refresh_list():
    contact_list.delete(0, tk.END)
    for c in contacts:
        contact_list.insert(tk.END, f"{c['name']} - {c['phone']}")

def search_contact():
    query = search_entry.get().lower()
    contact_list.delete(0, tk.END)

    for c in contacts:
        if query in c["name"].lower() or query in c["phone"]:
            contact_list.insert(tk.END, f"{c['name']} - {c['phone']}")

def select_contact(event):
    try:
        index = contact_list.curselection()[0]
        contact = contacts[index]

        name_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        address_entry.delete(0, tk.END)

        name_entry.insert(0, contact["name"])
        phone_entry.insert(0, contact["phone"])
        email_entry.insert(0, contact["email"])
        address_entry.insert(0, contact["address"])
    except:
        pass

def update_contact():
    try:
        index = contact_list.curselection()[0]
        contacts[index] = {
            "name": name_entry.get(),
            "phone": phone_entry.get(),
            "email": email_entry.get(),
            "address": address_entry.get()
        }
        refresh_list()
        clear_fields()
    except:
        messagebox.showwarning("Selection Error", "Select a contact to update")

def delete_contact():
    try:
        index = contact_list.curselection()[0]
        del contacts[index]
        refresh_list()
        clear_fields()
    except:
        messagebox.showwarning("Selection Error", "Select a contact to delete")

def clear_fields():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)

# Main window
root = tk.Tk()
root.title("Contact Book")
root.geometry("500x500")
root.configure(bg="#2c3e50")

# Title
tk.Label(root, text="Contact Book",
         font=("Arial", 20, "bold"),
         bg="#2c3e50", fg="white").pack(pady=10)

# Input frame
input_frame = tk.Frame(root, bg="#2c3e50")
input_frame.pack(pady=10)

tk.Label(input_frame, text="Name", bg="#2c3e50", fg="white").grid(row=0, column=0)
name_entry = tk.Entry(input_frame)
name_entry.grid(row=0, column=1)

tk.Label(input_frame, text="Phone", bg="#2c3e50", fg="white").grid(row=1, column=0)
phone_entry = tk.Entry(input_frame)
phone_entry.grid(row=1, column=1)

tk.Label(input_frame, text="Email", bg="#2c3e50", fg="white").grid(row=2, column=0)
email_entry = tk.Entry(input_frame)
email_entry.grid(row=2, column=1)

tk.Label(input_frame, text="Address", bg="#2c3e50", fg="white").grid(row=3, column=0)
address_entry = tk.Entry(input_frame)
address_entry.grid(row=3, column=1)

# Buttons
btn_frame = tk.Frame(root, bg="#2c3e50")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add",
          bg="#27ae60", fg="white",
          command=add_contact).grid(row=0, column=0, padx=5)

tk.Button(btn_frame, text="Update",
          bg="#f39c12", fg="white",
          command=update_contact).grid(row=0, column=1, padx=5)

tk.Button(btn_frame, text="Delete",
          bg="#c0392b", fg="white",
          command=delete_contact).grid(row=0, column=2, padx=5)

# Search
search_frame = tk.Frame(root, bg="#2c3e50")
search_frame.pack(pady=10)

search_entry = tk.Entry(search_frame)
search_entry.grid(row=0, column=0)

tk.Button(search_frame, text="Search",
          bg="#2980b9", fg="white",
          command=search_contact).grid(row=0, column=1, padx=5)

# Contact list
contact_list = tk.Listbox(root, width=50, height=10)
contact_list.pack(pady=10)
contact_list.bind("<<ListboxSelect>>", select_contact)

root.mainloop()
