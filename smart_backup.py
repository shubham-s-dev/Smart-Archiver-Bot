import os
import shutil
import pandas as pd

# --- 1. Setup ---
source_folder = "My_Work"        
backup_folder = "My_Work_Backup"    

# Excel ke liye khali list
log_data = []

# Hamein sirf ye files chahiye
important_extensions = [".pdf", ".docx", ".xlsx"]

print(f"Starting Backup from {source_folder}")

# --- 2. Destination Create (Backup folder banao) ---
if not os.path.exists(backup_folder):
    os.makedirs(backup_folder)
    print(f"Created backup folder: {backup_folder}")

# --- 3. Scan & Loop (Scanning) ---
files = os.listdir(source_folder)

for filename in files:

    source_path = os.path.join(source_folder, filename)
    
    # Sirf Files ko dekho (Folders ko ignore karo)
    if os.path.isfile(source_path):

        _, file_ext = os.path.splitext(filename)
        
        # --- 4. FILTER (Sirf kaam ki cheez) ---
        if file_ext in important_extensions:

            destination_path = os.path.join(backup_folder, filename)
            
            # --- 5. COPY ACTION (Ye hai main kaam) ---
            shutil.copy(source_path, destination_path)
            
            # File size nikalo (Optional - Report ke liye)
            size_kb = os.path.getsize(source_path) / 1024
            
            # --- 6. Logging (Entry karo register mein) ---
            log_data.append({
                "File Name": filename,
                "Size (KB)": round(size_kb, 2),
                "Status": "Backed Up"
            })
            
            print(f"   ✅ Copied: {filename}")

# --- 7. Excel Report ---
if len(log_data) > 0:
    df = pd.DataFrame(log_data)
    df.to_excel("Backup_Log.xlsx", index=False)
    print("\nBackup Complete! Check 'Backup_Log.xlsx'.")
else:
    print("\nNo important files found to backup.") 