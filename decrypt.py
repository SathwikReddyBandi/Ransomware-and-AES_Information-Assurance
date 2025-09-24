from cryptography.fernet import Fernet
import os

def load_key(filepath):
  with open(filepath, "rb") as f:
    key = f.read()
  return key

def decrypt_files(key, in_dir):
  fernet = Fernet(key)
  for root, _, files in os.walk(in_dir):
    for filename in files:
      if not (filename.endswith(".py") or filename.endswith(".key") or filename.endswith(".bat")):
        filepath = os.path.join(root, filename)
        if os.path.exists(filepath):
          with open(filepath, "rb") as f:
            encrypted_data = f.read()
          try:
            decrypted_data = fernet.decrypt(encrypted_data)
            with open(filepath, "wb") as f:
              f.write(decrypted_data)
          except Fernet.InvalidSignature:
            print(f"Warning: Invalid signature for file {filepath}, decryption failed.")

if __name__ == "__main__":
  
  key_filepath = "key_file.key"  
  key = load_key(key_filepath)

  in_dir = os.getcwd()
  #in_dir = "E:"
  decrypt_files(key, in_dir)

  print("Your files are decrypted successfully.")
