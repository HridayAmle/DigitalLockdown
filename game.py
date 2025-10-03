import os
import shutil
import time
import random
import tkinter as tk
from tkinter import messagebox, simpledialog
from PIL import Image, ImageTk

# Paths for encrypted folders
base_dir = os.path.expanduser(r"D:\ACM Event\acm-r5\Graphical\Digital_Lockdown")
vaults = {
    "Vault1": {"password": "acm", "path": os.path.join(base_dir, "Vault1")},
    "Vault2": {"password": "footsteps", "path": os.path.join(base_dir, "Vault2")},  # Changed password to 'footsteps'
    "FinalVault": {"password": "champion", "path": os.path.join(base_dir, "FinalVault")}
}

# Time-based lock (in seconds)
time_limit = 300  # Increased for solving the puzzle
start_time = time.time()

# Track completed vaults
completed_vaults = {"Vault1": False, "Vault2": False, "FinalVault": False}

# Flag to track if the FinalVault has been unlocked
final_vault_unlocked = False

# Function to check if the vault can be unlocked in the right order
def check_vault_order(vault_name):
    """Check if the vault is attempted in the correct order."""
    if vault_name == "Vault1":
        return True  # Vault1 can always be unlocked first
    if vault_name == "Vault2" and completed_vaults["Vault1"]:
        return True  # Vault2 can only be unlocked if Vault1 is completed
    if vault_name == "FinalVault" and completed_vaults["Vault2"]:
        return True  # FinalVault can only be unlocked if Vault2 is completed
    return False

def check_time():
    """Check if time is up and delete folders if necessary."""
    if time.time() - start_time > time_limit:
        # Lock FinalVault if the timer is up
        if os.path.exists(vaults["FinalVault"]["path"]):
            shutil.rmtree(vaults["FinalVault"]["path"])  # Delete FinalVault folder if time is up
        messagebox.showerror("Time's Up!", "You failed! Restart the game.")
        root.quit()

def create_confusing_files_for_vault1():
    """Create confusing files in Vault1 to mislead the player."""
    vault1_path = os.path.join(base_dir, "Vault1")  # Path to Vault1

    # Create the files with dummy or irrelevant content
    files_content = {
        "Readme.txt": "Riddle:\nThe more you take, the more you leave behind. What am I?",  # Actual riddle (changed name)
        "Notes.txt": "This is just a random note. Nothing important here.",
        "Instructions.txt": "Please read the instructions carefully.\nStep 1: Open the vault.\nStep 2: Solve the puzzle.",
        "Important_Info.txt": "You will find the password for Vault2 after completing the puzzle.",
        "RandomFile.txt": "This file is random and does not contain anything useful. Just some gibberish here: XDF#@!$^",
    }

    # Create all the files in Vault1
    for filename, content in files_content.items():
        file_path = os.path.join(vault1_path, filename)
        with open(file_path, "w") as file:
            file.write(content)
    
    # Optionally, you could also pop up a message when files are created
    messagebox.showinfo("Files Created", "Various files have been created in Vault1! Find the correct one with the riddle.")

def create_instructions_for_finalvault():
    """Create instructions for FinalVault in Vault2 after unlocking Vault2."""
    vault2_path = os.path.join(base_dir, "Vault2")

    # Create the instructions file for FinalVault
    instructions_content = """Congratulations on unlocking Vault2! 
Now, to unlock FinalVault, you must solve the word scramble puzzle.

One of the following words you need to unscramble is a password to the FinalVault:
1. 'company'
2. 'champion'
3. 'campaign'

Good luck on unlocking FinalVault!"""

    file_path = os.path.join(vault2_path, "FinalVault_Hint.txt")
    with open(file_path, "w") as file:
        file.write(instructions_content)

    # Optionally, pop up a message when instructions are created
    messagebox.showinfo("Instructions Created", "Instructions for FinalVault have been created in Vault2!")

def unlock_folder(vault_name):
    """Prompt for password and unlock the folder if correct."""
    check_time()  # Check time limit before allowing access

    # Check if the vault can be unlocked in the right order
    if not check_vault_order(vault_name):
        messagebox.showerror("Out of Order", f"You must unlock the previous vault first. Solve {vault_name} after completing the previous one.")
        return

    password = simpledialog.askstring("Enter Password", f"Enter password for {vault_name}:")
    if password == vaults[vault_name]["password"]:
        os.makedirs(vaults[vault_name]["path"], exist_ok=True)  # Unlock folder
        messagebox.showinfo("Access Granted", f"{vault_name} unlocked!")
        os.startfile(vaults[vault_name]["path"])  # Open the folder
        completed_vaults[vault_name] = True  # Mark vault as unlocked
        update_vault_buttons()  # Update button with checkmark

        # Create confusing files after unlocking Vault1
        if vault_name == "Vault1":
            create_confusing_files_for_vault1()

        # Create instructions for FinalVault after unlocking Vault2
        if vault_name == "Vault2":
            create_instructions_for_finalvault()

        # If FinalVault is unlocked, stop the timer
        if vault_name == "FinalVault":
            global final_vault_unlocked
            final_vault_unlocked = True
            messagebox.showinfo("Congratulations!", "Congratulations! You unlocked the FinalVault!")
            stop_timer()

    else:
        messagebox.showerror("Access Denied", "Incorrect password!")

def update_vault_buttons():
    """Update the buttons with a checkmark if the vault is completed."""
    for vault, completed in completed_vaults.items():
        if completed:
            vault_buttons[vault].config(text=f"{vault} ✔", state="disabled")
        else:
            vault_buttons[vault].config(text=vault, state="normal")

# Function for the math puzzle for Vault2
def number_lock_puzzle(vault_name):
    # Check if the vault can be unlocked in the right order
    if not check_vault_order(vault_name):
        messagebox.showerror("Out of Order", f"You must unlock the previous vault first. Solve {vault_name} after completing the previous one.")
        return

    """Solve a math equation to get into Vault2."""
    num1, num2 = random.randint(10, 30), random.randint(10, 30)
    correct_answer = num1 * num2  # The correct answer for the math puzzle

    # Ask the player for an integer input to solve the puzzle
    answer = simpledialog.askinteger("Math Challenge", f"What is {num1} × {num2}?")
    
    # If the player answers correctly, unlock Vault2
    if answer == correct_answer:
        messagebox.showinfo("Correct!", f"Correct Answer! Proceed to unlock Vault2")
        unlock_folder(vault_name)  # Unlock Vault2 if the puzzle is solved correctly
    else:
        messagebox.showerror("Incorrect!", "Try again!")  # Inform player if the answer is incorrect

# ---- WORD SCRAMBLE PUZZLE FOR FINALVAULT ----
def word_scramble_puzzle(vault_name):
    # Check if the vault can be unlocked in the right order
    if not check_vault_order(vault_name):
        messagebox.showerror("Out of Order", f"You must unlock the previous vault first. Solve {vault_name} after completing the previous one.")
        return

    """A scrambled word puzzle where the correct word is the password."""
    words = {
        "company": "npayocm",
        "champion": "pihocnam",
        "campaign": "gpaaminc"
    }
    
    scrambled = words[vaults[vault_name]["password"]]

    # Ask the player to unscramble the word
    answer = simpledialog.askstring("Word Scramble", f"Unscramble the password to Final Vault: {scrambled}")
    
    # Check if the answer is correct
    if answer == vaults[vault_name]["password"]:
        messagebox.showinfo("Congratulations!", "Congratulations on completing the game!")
        unlock_folder(vault_name)  # Unlock the corresponding vault
    else:
        messagebox.showerror("Incorrect!", "Try again!")  # Inform player if the answer is incorrect

# GUI Setup
root = tk.Tk()
root.title("Digital Lockdown")
root.geometry("300x300")

# Label that tells the user to solve the puzzle
tk.Label(root, text="Solve the puzzle to get the password").pack(pady=10)

# Create buttons for each vault
vault_buttons = {}
for vault in vaults.keys():
    if vault == "Vault2":
        # Bind the math puzzle function to Vault2 button
        vault_buttons[vault] = tk.Button(root, text=vault, command=lambda v=vault: number_lock_puzzle(v))
    elif vault == "FinalVault":
        # Bind the word scramble puzzle function to FinalVault button
        vault_buttons[vault] = tk.Button(root, text=vault, command=lambda v=vault: word_scramble_puzzle(v))
    else:
        vault_buttons[vault] = tk.Button(root, text=vault, command=lambda v=vault: puzzle_game(v))
    vault_buttons[vault].pack(pady=5)

update_vault_buttons()  # Initial update of vault buttons

# Timer Label
timer_label = tk.Label(root, text="05:00", font=("Helvetica", 16))
timer_label.pack(pady=10)

# Timer update function
def update_timer():
    """Update the countdown timer every second."""
    if final_vault_unlocked:
        return  # Stop the timer if FinalVault is unlocked
    
    remaining_time = time_limit - int(time.time() - start_time)
    
    if remaining_time <= 0:
        # Time is up, show dialog and close the game
        messagebox.showerror("Time's Up!", "Sorry, Time's up! Game Over")
        root.quit()
        return

    minutes = remaining_time // 60
    seconds = remaining_time % 60
    timer_label.config(text=f"{minutes:02}:{seconds:02}")
    root.after(1000, update_timer)  # Update every 1000 ms (1 second)

def stop_timer():
    """Stop the timer when FinalVault is unlocked."""
    global start_time
    start_time = time.time()  # Reset the timer

# ---- GRAPHICAL PUZZLE GAME ----
def puzzle_game(vault_name):
    """Launches a simple image-based puzzle. Solving it gives the password."""
    puzzle_window = tk.Toplevel(root)
    puzzle_window.title("Solve the Puzzle")
    
    # Load and prepare image
    image_path = r"D:\College (D)\ACM Event\acm-r5\Graphical\Digital_Lockdown\EntryPoint\puzzle_image.png"  # Ensure the image exists in the correct location
    original_image = Image.open(image_path).resize((300, 300))
    piece_size = 100

    # Create 3x3 grid of images
    pieces = []
    for row in range(3):
        for col in range(3):
            cropped = original_image.crop((col * piece_size, row * piece_size, (col + 1) * piece_size, (row + 1) * piece_size))
            pieces.append(cropped)

    # Shuffle the pieces
    shuffled_indices = list(range(len(pieces)))
    random.shuffle(shuffled_indices)

    # GUI Setup for puzzle window
    buttons = []
    photo_pieces = []
    piece_positions = shuffled_indices.copy()

    def swap_tiles(btn1, btn2):
        """Swap two tile images."""
        idx1, idx2 = buttons.index(btn1), buttons.index(btn2)
        photo_pieces[idx1], photo_pieces[idx2] = photo_pieces[idx2], photo_pieces[idx1]
        piece_positions[idx1], piece_positions[idx2] = piece_positions[idx2], piece_positions[idx1]
        btn1.config(image=photo_pieces[idx1])
        btn2.config(image=photo_pieces[idx2])

    # Convert pieces into Tkinter-compatible images
    correct_order = [ImageTk.PhotoImage(pieces[i]) for i in range(len(pieces))]
    photo_pieces = [ImageTk.PhotoImage(pieces[shuffled_indices[i]]) for i in range(len(pieces))]

    # Create buttons for each tile
    for i in range(3):
        row_buttons = []
        for j in range(3):
            idx = i * 3 + j
            btn = tk.Button(puzzle_window, image=photo_pieces[idx])
            btn.grid(row=i, column=j)
            row_buttons.append(btn)
        buttons.extend(row_buttons)

    # Allow clicking two tiles to swap
    selected = []
    def select_tile(btn):
        if len(selected) < 2:
            selected.append(btn)
        if len(selected) == 2:
            swap_tiles(selected[0], selected[1])
            selected.clear()

    # Bind buttons to selection function
    for btn in buttons:
        btn.config(command=lambda b=btn: select_tile(b))

    # Function to check if the puzzle is solved
    def check_puzzle():
        # Check if the current order of indices is the same as the correct order
        if piece_positions == list(range(len(pieces))):
            messagebox.showinfo("Puzzle Solved!", "You found the password!")
            unlock_folder(vault_name)  # Unlock the corresponding vault
            puzzle_window.quit()  # Close the puzzle window
        else:
            messagebox.showerror("Puzzle Incorrect", "The puzzle is not yet solved!")

    # Submit Button to check the puzzle solution
    submit_button = tk.Button(puzzle_window, text="Submit", command=check_puzzle)
    submit_button.grid(row=3, column=1, pady=10)  # Placing the Submit button below the grid

    puzzle_window.mainloop()

root.after(1000, update_timer)  # Start the timer update process
root.mainloop()
