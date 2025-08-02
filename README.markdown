# Safe Password Generator

A simple Python application that generates secure passwords with customizable length and assesses their strength.

## Features
- Generate random passwords with a minimum length of 5 characters.
- Ensures passwords include a mix of letters, numbers, and symbols.
- Assesses password strength (Weak, Medium, Strong, Very Strong).
- Copy generated passwords to the clipboard.

## Prerequisites
- Python 3.x
- Required packages: `pyperclip`

## Installation
1. Clone the repository:
   ```
   git clone https://github.com/yourusername/SafePasswordGenerator.git
   ```
2. Navigate to the project directory:
   ```
   cd SafePasswordGenerator
   ```
3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage
1. Run the script `SAFE_PASSWORD.py`:
   ```
   python SAFE_PASSWORD.py
   ```
2. Enter the desired password length in the GUI.
3. Click "Generate Password" to create a new password.
4. Use "Copy to Clipboard" to copy the generated password.
5. The strength of the password will be displayed.

## Files
- `SAFE_PASSWORD.py`: The main Python script with a Tkinter GUI.
- `SAFE_PASSWORD.ipynb`: Jupyter Notebook version of the script.

## Contributing
Feel free to fork this repository and submit pull requests. For major changes, please open an issue first to discuss.

## License
[Add your license here, e.g., MIT License] (optional)