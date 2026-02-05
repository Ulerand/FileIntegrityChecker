import hashlib
import os

def calc_primary_hash(file_path, hash_algorithm='sha256'): #function to calculate hash of file to check it later
    h = hashlib.new(hash_algorithm)
    
    with open(file_path, 'rb') as f:
        while chunk := f.read(4096):
            h.update(chunk)
        prime_hash = h.hexdigest()
        print(f"Hash of the file /'{file_path}/' for now is: {prime_hash}")
    return prime_hash

def save_hash_to_file(primary_file_path, hash_value, hash_file_path = None): #function to save hash to a file
    if hash_file_path is None:
        hash_file_path = os.path.join(os.path.dirname(__file__), "Hashes.txt")

    
    with open(hash_file_path, 'a') as f:
        f.write(hash_value + '|' + primary_file_path + '\n')
    print(f"Primary hash saved.")
    return

def check_file_integrity(file_path, hash_file_path = None, hash_algoritm = 'sha256', is_saved = True):
    if hash_file_path is None:
        hash_file_path = os.path.join(os.path.dirname(__file__), "Hashes.txt")

    if not os.path.exists(hash_file_path):
        with open(hash_file_path, 'a') as f:
            pass 
        print(f"[Info] New hash database created at: {hash_file_path}")
        return False

    # Search for saved hash corresponding to the file path
    with open(hash_file_path, 'r') as f:
        saved_hash_line = None
        for line in f:
            if '|' in line:
                stored_hash, stored_path = line.split('|',1)
                
                if stored_path.strip() == file_path:
                    saved_hash_line = stored_hash.strip()
                    break
   
    if saved_hash_line == None:
        print(f"No saved hash found for the file /'{file_path}/' in /'{hash_file_path}/'. \n")
        return False
    
    # Calculate current hash of the file
    current_hash = calc_primary_hash(file_path, hash_algoritm)
    # Compare saved hash with current hash
    if saved_hash_line == current_hash:
        print('-' * 50)
        print(f'[PASS] The file /"{file_path}/" is unaltered. Integrity check passed.')
        print('-' * 50)
    else:
        print('-' * 50)
        print(f'[FAIL] The file /"{file_path}/" has been altered! Integrity check failed! \n Warning!!!!!!!!!')
        print('-' * 50)
    return True

if __name__ == '__main__':

    file_path = input("File Integrity Checker. Enter the file path to check: ").strip('\"')
    is_saved = check_file_integrity(file_path)
    if is_saved == False:
        save_option = input("Do you want to save the current hash for future integrity checks? (y/n): ")
        if save_option.lower() == 'y':
            primary_hash = calc_primary_hash(file_path)
            save_hash_to_file(file_path, primary_hash)
        else:
            print("Hash not saved. Exiting.")    