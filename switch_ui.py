"""
Script to switch between old and new UI templates
Run this to activate the new modern UI design
"""
import os
import shutil

# Template mappings (old -> new)
TEMPLATE_MAPPINGS = {
    'base.html': 'new_base.html',
    'index.html': 'new_index.html',
    'UserLogin.html': 'new_UserLogin.html',
    'AdminLogin.html': 'new_AdminLogin.html',
    'UserRegistrations.html': 'new_UserRegistrations.html',
    'users/userbase.html': 'users/new_userbase.html',
    'users/UserHome.html': 'users/new_UserHome.html',
    'users/predictForm1.html': 'users/new_predictForm1.html',
    'users/training.html': 'users/new_training.html',
    'users/viewdataset.html': 'users/new_viewdataset.html',
}

def backup_old_templates():
    """Backup old templates"""
    base_path = 'assets/templates'
    backup_path = 'assets/templates/old_backup'

    os.makedirs(backup_path, exist_ok=True)
    os.makedirs(os.path.join(backup_path, 'users'), exist_ok=True)

    print("Backing up old templates...")
    for old_file in TEMPLATE_MAPPINGS.keys():
        old_path = os.path.join(base_path, old_file)
        backup_file = os.path.join(backup_path, old_file)

        if os.path.exists(old_path):
            shutil.copy2(old_path, backup_file)
            print(f"  [OK] Backed up: {old_file}")

def activate_new_ui():
    """Activate new UI by renaming new templates"""
    base_path = 'assets/templates'

    print("\nActivating new UI...")
    for old_file, new_file in TEMPLATE_MAPPINGS.items():
        old_path = os.path.join(base_path, old_file)
        new_path = os.path.join(base_path, new_file)

        if os.path.exists(new_path):
            # Remove old file if exists
            if os.path.exists(old_path):
                os.remove(old_path)

            # Copy new file to old name
            shutil.copy2(new_path, old_path)
            print(f"  [OK] Activated: {old_file}")

def restore_old_ui():
    """Restore old UI from backup"""
    base_path = 'assets/templates'
    backup_path = 'assets/templates/old_backup'

    if not os.path.exists(backup_path):
        print("No backup found. Cannot restore old UI.")
        return

    print("\nRestoring old UI...")
    for old_file in TEMPLATE_MAPPINGS.keys():
        backup_file = os.path.join(backup_path, old_file)
        old_path = os.path.join(base_path, old_file)

        if os.path.exists(backup_file):
            shutil.copy2(backup_file, old_path)
            print(f"  [OK] Restored: {old_file}")

def main():
    print("="*60)
    print("QR Shield - UI Switcher")
    print("="*60)
    print("\nOptions:")
    print("1. Activate New Modern UI")
    print("2. Restore Old UI")
    print("3. Exit")

    choice = input("\nEnter your choice (1-3): ").strip()

    if choice == '1':
        backup_old_templates()
        activate_new_ui()
        print("\n" + "="*60)
        print("SUCCESS! New modern UI activated.")
        print("Restart your Django server to see the changes.")
        print("="*60)
    elif choice == '2':
        restore_old_ui()
        print("\n" + "="*60)
        print("SUCCESS! Old UI restored.")
        print("Restart your Django server to see the changes.")
        print("="*60)
    elif choice == '3':
        print("Exiting...")
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()
