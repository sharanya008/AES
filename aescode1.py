import tkinter as tk
from tkinter import messagebox
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64

# === AES Functions ===
def encrypt_aes(plaintext, key):
    cipher = AES.new(key, AES.MODE_ECB)
    padded_text = pad(plaintext.encode(), AES.block_size)
    encrypted_bytes = cipher.encrypt(padded_text)
    return base64.b64encode(encrypted_bytes).decode()

def decrypt_aes(ciphertext_b64, key):
    try:
        cipher = AES.new(key, AES.MODE_ECB)
        encrypted_bytes = base64.b64decode(ciphertext_b64)
        decrypted_padded = cipher.decrypt(encrypted_bytes)
        return unpad(decrypted_padded, AES.block_size).decode()
    except Exception as e:
        return f"❌ Decryption failed: {e}"

# === GUI App ===
def run_gui():
    def perform_encryption():
        pt = plaintext_entry.get("1.0", tk.END).strip()
        key_input = key_entry.get().strip().encode()

        if len(key_input) not in [16, 24, 32]:
            messagebox.showerror("Key Error", "Key must be 16, 24, or 32 bytes.")
            return

        ct = encrypt_aes(pt, key_input)
        ciphertext_output.delete("1.0", tk.END)
        ciphertext_output.insert(tk.END, ct)

    def perform_decryption():
        ct = ciphertext_output.get("1.0", tk.END).strip()
        key_input = key_entry.get().strip().encode()

        if len(key_input) not in [16, 24, 32]:
            messagebox.showerror("Key Error", "Key must be 16, 24, or 32 bytes.")
            return

        pt = decrypt_aes(ct, key_input)
        decrypted_output.delete("1.0", tk.END)
        decrypted_output.insert(tk.END, pt)

    # Create GUI window
    root = tk.Tk()
    root.title("AES Encryption/Decryption GUI")
    root.geometry("600x600")
    root.resizable(False, False)

    # Labels and Inputs
    tk.Label(root, text="🔑 Secret Key (16/24/32 bytes):", font=("Arial", 10, "bold")).pack()
    key_entry = tk.Entry(root, width=60)
    key_entry.pack(pady=5)

    tk.Label(root, text="📥 Plaintext:", font=("Arial", 10, "bold")).pack()
    plaintext_entry = tk.Text(root, height=5, width=70)
    plaintext_entry.pack(pady=5)

    tk.Button(root, text="🔒 Encrypt", command=perform_encryption, bg="lightblue", font=("Arial", 10, "bold")).pack(pady=5)

    tk.Label(root, text="📤 Ciphertext (Base64):", font=("Arial", 10, "bold")).pack()
    ciphertext_output = tk.Text(root, height=5, width=70)
    ciphertext_output.pack(pady=5)

    tk.Button(root, text="🔓 Decrypt", command=perform_decryption, bg="lightgreen", font=("Arial", 10, "bold")).pack(pady=5)

    tk.Label(root, text="✅ Decrypted Plaintext:", font=("Arial", 10, "bold")).pack()
    decrypted_output = tk.Text(root, height=5, width=70)
    decrypted_output.pack(pady=5)

    # Start the GUI loop
    root.mainloop()

if __name__ == "__main__":
    run_gui()
