import os

def rename_files():
    # স্ক্রিপ্টটি যে ফোল্ডারে আছে তার ভেতরের ফাইলগুলো দেখবে
    current_directory = os.path.dirname(os.path.abspath(__file__))
    
    renamed_count = 0
    skipped_count = 0

    print("রিনেম করার কাজ শুরু হচ্ছে...")
    
    for filename in os.listdir(current_directory):
        # যদি ফাইলে '.ftc.png' থাকে
        if filename.endswith('.ftc.png'):
            # '.ftc.png' পরিবর্তন করে '.png' করা হবে
            new_filename = filename.replace('.ftc.png', '.png')
            
            old_filepath = os.path.join(current_directory, filename)
            new_filepath = os.path.join(current_directory, new_filename)
            
            # রিনেম করা
            try:
                os.rename(old_filepath, new_filepath)
                print(f"Renamed: {filename} -> {new_filename}")
                renamed_count += 1
            except Exception as e:
                print(f"Error renaming {filename}: {e}")
                skipped_count += 1
                
    print("\n-------------------------------------------")
    print(f"কাজ সম্পন্ন হয়েছে! মোট {renamed_count}টি ফাইল রিনেম করা হয়েছে।")
    if skipped_count > 0:
        print(f"ব্যর্থ হয়েছে: {skipped_count}টি ফাইল।")
    print("-------------------------------------------")

if __name__ == "__main__":
    rename_files()