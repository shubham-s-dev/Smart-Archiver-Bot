# The Smart Archiver (Automated Backup System)

A Python automation tool that intelligently scans your working directories, filters out critical documents (`.pdf`, `.docx`, `.xlsx`), and securely backs them up to a separate location. It also generates an audit report in Excel.

## Key Features
* **Selective Backup:** Ignores heavy media files (movies, mp3) and only saves documents.
* **Auto-Organization:** Creates backup directories automatically.
* **Audit Trail:** Generates a `Backup_Log.xlsx` detailing every file copied and its size.
* **Safe-Copy:** Uses Copy logic (not Move) to ensure original files remain untouched.

## Built With
* **Python 3**
* **OS & Shutil** (File System Operations)
* **Pandas** (Reporting)

## How to Run

1.  **Setup:**
    Ensure you have source files in a folder named `My_Work` (or configure the script).

2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Script:**
    ```bash
    python smart_backup.py
    ```

4.  **Result:**
    Check the `My_Work_Backup` folder for files and `Backup_Log.xlsx` for the report.

shubham-s-dev
*Created as part of System Automation Training.*