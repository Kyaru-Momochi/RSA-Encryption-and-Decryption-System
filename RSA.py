import tkinter as tk
import os, sys, pygame
import pyperclip
from tkinter import messagebox
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives import serialization

# 获取当前脚本目录
base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
# 初始化 Pygame 音频模块
pygame.mixer.init()

# 生成RSA密钥对并保存到文件
def generate_keys():
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )#生成私钥
    public_key = private_key.public_key()#生成公钥
    save_keys(private_key, public_key)#保存密钥
    return None

#保存密钥
def save_keys(private_key, public_key):
    pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )
    #私钥保存
    with open("private_key.pem", "wb") as key_file:
        key_file.write(pem)

    pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )
    #公钥保存
    with open("public_key.pem", "wb") as key_file:
        key_file.write(pem)

    messagebox.showinfo("信息", "密钥已保存！请把公钥发送给其他人。")#保存成功弹窗

# 从文件加载RSA公钥
def load_public_key():
    try:
        with open("public_key.pem", "rb") as key_file:
            public_key = serialization.load_pem_public_key(
                key_file.read(),
            )
    except FileNotFoundError:
        messagebox.showerror("错误", "未找到公钥文件！")
    except Exception as e:
        messagebox.showerror("错误", f"加载公钥失败：{e}")
    else:
        return public_key

# 从文件加载RSA私钥
def load_private_key():
    try:
        with open("private_key.pem", "rb") as key_file:
            private_key = serialization.load_pem_private_key(
                key_file.read(),
                password=None,
        )
    except FileNotFoundError:
        messagebox.showerror("错误", "未找到私钥文件！")
    except Exception as e:
        messagebox.showerror("错误", f"加载私钥失败：{e}")
    else:
        return private_key

#加密函数
def encrypt_message():
    public_key = load_public_key()#加载公钥
    message = entry1.get()#从输入框获取要加密的明文
    encrypted_message = public_key.encrypt(
        message.encode(),#将明文转换为字节流
        padding.OAEP(#
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    entry_encrypted1.delete(0, tk.END)#清空密文输出框
    entry_encrypted1.insert(0, encrypted_message.hex())#输出密文

#解密函数
def decrypt_message():
    private_key = load_private_key()#加载私钥
    encrypted_message = entry_encrypted2.get()
    encrypted_message_bytes = bytes.fromhex(encrypted_message)
    decrypted_message = private_key.decrypt(
        encrypted_message_bytes,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    entry_decrypted.delete(0, tk.END)
    entry_decrypted.insert(0, decrypted_message.decode())

#复制内容
def copy_encrypted():
    entry_text = entry_encrypted1.get()
    pyperclip.copy(entry_text)
    messagebox.showinfo("信息", "密文已复制到剪贴板！")


# 加载背景音乐
music_path = os.path.join(base_path, "background-music.mp3")
pygame.mixer.music.load(music_path)
pygame.mixer.music.play(-1)  # 循环播放
pygame.mixer.music.set_volume(0.3)

# 静音/取消静音
def toggle_mute():
    if pygame.mixer.music.get_volume() > 0:
        pygame.mixer.music.set_volume(0)
        mute_button.config(text="取消静音")
    else:
        pygame.mixer.music.set_volume(0.3)
        mute_button.config(text="静音")

###########GUI部分##############
#绑定按钮事件
def on_enter(e):
    e.widget.config(bg='#1ABC9C')

def on_leave(e):
    e.widget.config(bg='#3498DB')

#显示加密模块
def display_encrypt():
    label_encrypted2.place_forget()
    entry_encrypted2.place_forget()
    label_decrypted.place_forget()
    entry_decrypted.place_forget()
    button_decrypt.place_forget()
    button_generate.place_forget()
    label_rigts.pack_forget()
    label1.place(x=50, y=50)
    entry1.place(x=170, y=53)
    label_encrypted1.place(x=50, y=80)
    entry_encrypted1.place(x=170, y=83)
    button_encrypt.place(x=150, y=140, width=100, height=50)
    button_copy.place(x=300, y=140, width=100, height=50)
    label_rigts.pack(side="bottom")

#显示解密模块
def display_decrypt():
    label1.place_forget()
    entry1.place_forget()
    label_encrypted1.place_forget()
    entry_encrypted1.place_forget()
    button_encrypt.place_forget()
    button_copy.place_forget()
    label_rigts.pack_forget()
    label_encrypted2.place(x=50, y=50)
    entry_encrypted2.place(x=170, y=53)
    label_decrypted.place(x=50, y=80)
    entry_decrypted.place(x=170, y=83)
    button_generate.place(x=150, y=140, width=120, height=50)
    button_decrypt.place(x=300, y=140, width=100, height=50)
    label_rigts.pack(side="bottom")

# 创建Tkinter窗口
root = tk.Tk()
root.title("RSA 加密/解密")
root.geometry("600x400")

#创建菜单
menu = tk.Menu(root)
root.config(menu=menu)
#创建功能选项
function_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="功能", menu=function_menu)
function_menu.add_command(label="加密", command=display_encrypt)
function_menu.add_command(label="解密", command=display_decrypt)
label_rigts = tk.Label(root, text="github.com/Kyaru-Momochi", font=("黑体", 8))
mute_button = tk.Button(root, text="静音", command=toggle_mute)

# 加密端标签和输入框
label1 = tk.Label(root, text="输入明文:", font=("黑体", 14))
entry1 = tk.Entry(root, width=55)
label_encrypted1 = tk.Label(root, text="加密后密文:", font=("黑体", 14))
entry_encrypted1 = tk.Entry(root, width=55)
# 加密端按钮
button_encrypt = tk.Button(root, text="加密", command=encrypt_message, bg='#3498DB', fg='#ECF0F1', activebackground='#2980B9', bd=0, highlightthickness=0, font=("黑体", 12))
button_encrypt.bind("<Enter>", on_enter)
button_encrypt.bind("<Leave>", on_leave)
button_copy = tk.Button(root, text="复制密文", command=copy_encrypted, bg='#3498DB', fg='#ECF0F1', activebackground='#2980B9', bd=0, highlightthickness=0, font=("黑体", 12))
button_copy.bind("<Enter>", on_enter)
button_copy.bind("<Leave>", on_leave)
#解密端标签和输入框
label_encrypted2 = tk.Label(root, text="输入密文:", font=("黑体", 14))
entry_encrypted2 = tk.Entry(root, width=55)
label_decrypted = tk.Label(root, text="解密后明文:", font=("黑体", 14))
entry_decrypted = tk.Entry(root, width=55)
#解密端按钮
button_generate = tk.Button(root, text="生成并保存密钥", command=generate_keys, bg='#3498DB', fg='#ECF0F1', activebackground='#2980B9', bd=0, highlightthickness=0, font=("黑体", 12))
button_decrypt = tk.Button(root, text="解密", command=decrypt_message, bg='#3498DB', fg='#ECF0F1', activebackground='#2980B9', bd=0, highlightthickness=0, font=("黑体", 12))
button_generate.bind("<Enter>", on_enter)
button_decrypt.bind("<Enter>", on_enter)
button_generate.bind("<Leave>", on_leave)
button_decrypt.bind("<Leave>", on_leave)

#默认显示加密端
label1.place(x=50, y=50)
entry1.place(x=170, y=53)
label_encrypted1.place(x=50, y=80)
entry_encrypted1.place(x=170, y=83)
button_encrypt.place(x=150, y=140, width=100, height=50)
button_copy.place(x=300, y=140, width=100, height=50)
label_rigts.pack(side="bottom")
mute_button.pack(anchor="ne")

#窗口循环
root.mainloop()
