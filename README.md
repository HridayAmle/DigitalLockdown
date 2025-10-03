# Digital Lockdown: A Puzzle Escape Game

"Digital Lockdown" is a timed, multi-stage puzzle escape game built with Python and the **Tkinter** GUI framework. Players must solve a series of puzzles in a specific order to unlock three "vaults" before the timer runs out. Each vault presents a different type of challenge, testing the player's logic, math, and word-solving skills.

![Python Badge](https://img.shields.io/badge/Language-Python-blue?style=for-the-badge&logo=python)
![Tkinter Badge](https://img.shields.io/badge/UI-Tkinter-orange?style=for-the-badge)
![License Badge](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

---

## 🎮 Gameplay & Features

-   **Timed Challenge**: Players have a **5-minute** countdown to unlock all three vaults. Failing to do so results in a game over.
-   **Sequential Puzzles**: Vaults must be unlocked in order (**Vault1 → Vault2 → FinalVault**). You cannot access a later vault without completing the previous one.
-   **Interactive GUI**: A simple and clean graphical user interface built with Tkinter.
-   **Variety of Puzzles**:
    1.  **Vault1 (Image Jigsaw Puzzle)**: Unlocks after solving a 3x3 graphical jigsaw puzzle. Misleading text files are created to distract the player.
    2.  **Vault2 (Math Challenge)**: Requires solving a random multiplication problem.
    3.  **FinalVault (Word Scramble)**: Players must unscramble a word to find the final password and win the game.
-   **File System Interaction**: The game creates and deletes folders (`Vault1`, `Vault2`, `FinalVault`) on your file system as you play, simulating a real "digital lockdown" scenario.

---

## ⚙️ Tech Stack

-   **Language:** Python
-   **Libraries:**
    -   `tkinter`: For the graphical user interface.
    -   `PIL` (Pillow): For image manipulation in the jigsaw puzzle.
    -   Standard libraries: `os`, `shutil`, `time`, `random`.

---

## 🚀 Getting Started

Follow these instructions to get the game set up and running on your local machine.

### Prerequisites

You need to have Python 3 installed. You will also need the **Pillow** library for the image puzzle.

-   [Download Python](https://www.python.org/downloads/)

### Installation

1.  **Clone the repository (or download the files):**
    ```sh
    git clone <your-repository-url>
    cd <your-repository-directory>
    ```

2.  **Install the Pillow library:**
    Open your terminal or command prompt and run:
    ```sh
    pip install Pillow
    ```

3.  **Set up the project structure:**
    The script expects a specific directory structure. You must create the necessary folders and place the puzzle image inside.

    -   Create the base directory `D:\ACM Event\acm-r5\Graphical\Digital_Lockdown`.
    -   Inside that, create another directory named `EntryPoint`.
    -   Place your puzzle image inside `EntryPoint` and name it `puzzle_image.png`.

    Your final file structure should look like this:
    ```
    D:
    └── ACM Event/
        └── acm-r5/
            └── Graphical/
                └── Digital_Lockdown/
                    ├── your_script_name.py  <-- The main game script
                    └── EntryPoint/
                        └── puzzle_image.png <-- The image for the jigsaw puzzle
    ```
    **Note:** You can change the base directory path by modifying the `base_dir` variable in the script.

### How to Run

1.  Navigate to the directory containing your script in the terminal.
2.  Run the game with the following command:
    ```sh
    python your_script_name.py
    ```
    (Replace `your_script_name.py` with the actual name of your Python file).

---

## 📖 How to Play

1.  **Start the Game**: Run the script. A window with three vault buttons and a 5-minute timer will appear.
2.  **Unlock Vault1**:
    -   Click the **"Vault1"** button. This will launch a 3x3 jigsaw puzzle.
    -   Click on any two tiles to swap them.
    -   Arrange the tiles to form the correct image and click **"Submit"**.
    -   If correct, you will be prompted for a password. The password is **`acm`**.
    -   A folder named `Vault1` will be created with several misleading text files. One of them (`Readme.txt`) contains a riddle whose answer is the password for the next stage.
3.  **Unlock Vault2**:
    -   The riddle's answer is **`footsteps`**.
    -   Click the **"Vault2"** button. You'll be presented with a math problem.
    -   Solve the multiplication problem correctly.
    -   When prompted for the password, enter **`footsteps`**.
    -   `Vault2` will be unlocked, and a hint file for the `FinalVault` will be created inside it.
4.  **Unlock the FinalVault**:
    -   Click the **"FinalVault"** button. This will start a word scramble puzzle.
    -   Unscramble the letters to find the correct word. The hint is in the text file inside `Vault2`.
    -   The unscrambled word is the password: **`champion`**.
    -   Enter the password to unlock the `FinalVault`.
5.  **Win**: If you unlock the `FinalVault` before the timer runs out, you win the game! Congratulations!

---

## 📄 License

This project is licensed under the MIT License.