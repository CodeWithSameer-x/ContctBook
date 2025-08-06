
import tkinter as tk
from tkinter import messagebox

# Contact storage (in-memory dictionary)
contacts = {}

# Add contact function
def add_contact():
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()
    address = address_entry.get().strip()

    if not name or not phone:
        messagebox.showerror("Error", "Name and Phone are required.")
        return

    contacts[phone] = {"name": name, "email": email, "address": address}
    messagebox.showinfo("Success", "Contact added successfully.")
    clear_fields()
    view_contacts()

# View all contacts
def view_contacts():
    contact_list.delete(0, tk.END)
    for phone, data in contacts.items():
        contact_list.insert(tk.END, f"{data['name']} - {phone}")

# Search contact
def search_contact():
    query = search_entry.get().strip().lower()
    contact_list.delete(0, tk.END)
    for phone, data in contacts.items():
        if query in data['name'].lower() or query in phone:
            contact_list.insert(tk.END, f"{data['name']} - {phone}")

# Select contact from list
def select_contact(event):
    try:
        selected = contact_list.get(contact_list.curselection())
        phone = selected.split(" - ")[1]
        contact = contacts[phone]
        name_entry.delete(0, tk.END)
        name_entry.insert(0, contact['name'])
        phone_entry.delete(0, tk.END)
        phone_entry.insert(0, phone)
        email_entry.delete(0, tk.END)
        email_entry.insert(0, contact['email'])
        address_entry.delete(0, tk.END)
        address_entry.insert(0, contact['address'])
    except:
        pass

# Update contact
def update_contact():
    phone = phone_entry.get().strip()
    if phone in contacts:
        contacts[phone] = {
            "name": name_entry.get().strip(),
            "email": email_entry.get().strip(),
            "address": address_entry.get().strip()
        }
        messagebox.showinfo("Updated", "Contact updated successfully.")
        view_contacts()
    else:
        messagebox.showerror("Error", "Contact not found.")

# Delete contact
def delete_contact():
    phone = phone_entry.get().strip()
    if phone in contacts:
        del contacts[phone]
        messagebox.showinfo("Deleted", "Contact deleted successfully.")
        clear_fields()
        view_contacts()
    else:
        messagebox.showerror("Error", "Contact not found.")

# Clear all input fields
def clear_fields():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)

# GUI setup
root = tk.Tk()
root.title("Simple Contact Book")
root.geometry("500x600")
root.resizable(False, False)

# Labels and Entry fields
tk.Label(root, text="Store Name:").pack()
name_entry = tk.Entry(root, width=40)
name_entry.pack()

tk.Label(root, text="Phone Number:").pack()
phone_entry = tk.Entry(root, width=40)
phone_entry.pack()

tk.Label(root, text="Email:").pack()
email_entry = tk.Entry(root, width=40)
email_entry.pack()

tk.Label(root, text="Address:").pack()
address_entry = tk.Entry(root, width=40)
address_entry.pack()

# Buttons
tk.Button(root, text="Add Contact", width=15, bg="#4caf50", fg="white", command=add_contact).pack(pady=5)
tk.Button(root, text="Update Contact", width=15, bg="#2196f3", fg="white", command=update_contact).pack(pady=5)
tk.Button(root, text="Delete Contact", width=15, bg="#f44336", fg="white", command=delete_contact).pack(pady=5)

# Search bar
tk.Label(root, text="Search (name or phone):").pack(pady=5)
search_entry = tk.Entry(root, width=30)
search_entry.pack()
tk.Button(root, text="Search", command=search_contact).pack(pady=5)

# Contact list display
contact_list = tk.Listbox(root, width=60, height=10)
contact_list.pack(pady=10)
contact_list.bind("<<ListboxSelect>>", select_contact)

tk.Button(root, text="View All Contacts", command=view_contacts).pack()

# Run the app
root.mainloop()
