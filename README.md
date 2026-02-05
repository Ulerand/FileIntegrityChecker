# Simple Python Integrity Checker

A lightweight CLI tool to calculate SHA-256 hashes of files and detect unauthorized changes.


## Usage
1. Run the script:
   
       ```bash python
       integrity_checker.py

2. Enter the file path when prompted.

3. If the file is new, the script will ask to save its hash.

4. If the file is known, the script will compare the current state against the saved hash.
