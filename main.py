

# Import tkinter module for creating GUI applications
import tkinter as tk

# Import submodule filedialog for open/save dialogs and submodule messagebox for popups
from tkinter import filedialog, messagebox


# -------------------- MAIN WINDOW --------------------

# Create main application window
root = tk.Tk()

# Set window title
root.title("Simple Text Editor")

# Set window size
root.geometry("800x600")


# -------------------- TEXT EDITOR AREA --------------------

# Create text editor area
text = tk.Text(
    root,                    # Parent window
    wrap=tk.WORD,            # Wrap text by words (not characters)
    font=("Helvetica", 12)   # Font style and size
)

# Make text area fill the entire window
text.pack(expand=True, fill=tk.BOTH)


# -------------------- FILE FUNCTIONS --------------------

# Function to create a new file (clear all text)
def new_file():
    # Delete all text from the text box (from start to end)
    text.delete(1.0, tk.END)


# Function to open an existing text file
def open_file():
    # Open file dialog to select a text file
    file_path = filedialog.askopenfilename(
        defaultextension=".txt",            # Default file extension
        filetypes=[("Text Files", "*.txt")] # Allow only .txt files
    )

    # Check if a file is selected
    if file_path:
        # Open the selected file in read mode
        with open(file_path, "r") as file:
            # Clear old text from editor
            text.delete(1.0, tk.END)
            # Insert file content into the text editor
            text.insert(tk.END, file.read())

def update_status(event=None):
    content = text.get(1.0, tk.END)
    words = len(content.split())
    chars = len(content) - 1
    status_bar.config(text=f"Words: {words} | Characters: {chars}")

text.bind("<KeyRelease>", update_status)


def zoom_in():
    global current_font_size
    current_font_size += 2
    text.config(font=("Helvetica", current_font_size))

def zoom_out():
    global current_font_size
    current_font_size -= 2
    text.config(font=("Helvetica", current_font_size))

recent_files = []

def open_file():
    global recent_files
    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if file_path:
        with open(file_path, "r") as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END, file.read())
        if file_path not in recent_files:
            recent_files.append(file_path)

import os

if os.path.exists("autosave.txt"):
    if messagebox.askyesno("Recovery", "Recover unsaved file?"):
        with open("autosave.txt", "r") as f:
            text.insert(tk.END, f.read())

# Function to save the current text to a file
def save_file():
    # Open save file dialog
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",            # Default file extension
        filetypes=[("Text Files", "*.txt")] # Allow only .txt files
    )
    if file_path:
        # Open file in write mode
        with open(file_path, "w") as file:
            # Write text editor content into file
            file.write(text.get(1.0, tk.END))

        # Show success message after saving file
        messagebox.showinfo("Info", "File saved successfully!")
def find_text():
    find_window = tk.Toplevel(root)
    find_window.title("Find")

    tk.Label(find_window, text="Find:").pack(side=tk.LEFT)
    entry = tk.Entry(find_window)
    entry.pack(side=tk.LEFT)

    def search():
        text.tag_remove("highlight", 1.0, tk.END)
        word = entry.get()
        if word:
            start = "1.0"
            while True:
                start = text.search(word, start, stopindex=tk.END)
                if not start:
                    break
                end = f"{start}+{len(word)}c"
                text.tag_add("highlight", start, end)
                start = end
            text.tag_config("highlight", background="yellow")

    tk.Button(find_window, text="Find", command=search).pack(side=tk.LEFT)



# dark/light mode 

dark_mode = False

def toggle_dark_mode():
    global dark_mode
    if not dark_mode:
        text.config(bg="#2b2b2b", fg="white", insertbackground="white")
        root.config(bg="#2b2b2b")
        dark_mode = True
    else:
        text.config(bg="white", fg="black", insertbackground="black")
        root.config(bg="white")
        dark_mode = False

def auto_save():
    try:
        with open("autosave.txt", "w") as file:
            file.write(text.get(1.0, tk.END))
    except:
        pass
    root.after(30000, auto_save)  # Every 30 seconds

auto_save()

# -------------------- MENU BAR --------------------


# Create menu bar
menu = tk.Menu(root)

# Attach menu bar to the window
root.config(menu=menu)

# Create File menu
# Dropdown under File which has options like New, Open, Save, Exit
file_menu = tk.Menu(menu)

toolbar = tk.Frame(root, bg="lightgray")
toolbar.pack(side=tk.TOP, fill=tk.X)

tk.Button(toolbar, text="New", command=new_file).pack(side=tk.LEFT)
tk.Button(toolbar, text="Open", command=open_file).pack(side=tk.LEFT)
tk.Button(toolbar, text="Save", command=save_file).pack(side=tk.LEFT)


def hindi_ui():
    file_menu.entryconfig(0, label="नया")
    file_menu.entryconfig(1, label="खोलें")
    file_menu.entryconfig(2, label="सेव करें")

def english_ui():
    file_menu.entryconfig(0, label="New")
    file_menu.entryconfig(1, label="Open")
    file_menu.entryconfig(2, label="Save")

lang_menu = tk.Menu(menu)
menu.add_cascade(label="Language", menu=lang_menu)
lang_menu.add_command(label="English", command=english_ui)
lang_menu.add_command(label="Hindi", command=hindi_ui)

# Add File menu to menu bar
menu.add_cascade(label="File", menu=file_menu)

# Add New option to File menu
file_menu.add_command(label="New", command=new_file)

# Add Open option to File menu
file_menu.add_command(label="Open", command=open_file)


edit_menu = tk.Menu(menu)
menu.add_cascade(label="Edit", menu=edit_menu)
edit_menu.add_command(label="Find", command=find_text)

# Add Save option to File menu
file_menu.add_command(label="Save", command=save_file)

# Add a separator line in menu
file_menu.add_separator()

# Add Exit option to close the application
file_menu.add_command(label="Exit", command=root.quit)

view_menu = tk.Menu(menu)
menu.add_cascade(label="View", menu=view_menu)
view_menu.add_command(label="Toggle Dark Mode", command=toggle_dark_mode)

status_bar = tk.Label(root, text="Words: 0 | Characters: 0", anchor="e")
status_bar.pack(side=tk.BOTTOM, fill=tk.X)

def confirm_exit():
    if messagebox.askyesno("Exit", "Do you want to exit?"):
        root.quit()

file_menu.add_command(label="Exit", command=confirm_exit)

# -------------------- RUN APPLICATION --------------------

# Run the application continuously
# Starts and keeps the window open
root.mainloop()

