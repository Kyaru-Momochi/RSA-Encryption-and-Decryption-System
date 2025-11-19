# RSA-Encryption-and-Decryption-System
A simple APP based on Python implemented RSA encryption and decryption

## 基本原理

RSA 是第一个比较完善的公开密钥算法，常用于信息加密和数字签名，它的安全性基于大数分解的难度，常用密钥长度有 512 位、2048 位十进制数，甚至更多，这使得暴力破解 RSA 的密文几乎不可能。 
RSA 算法过程： 
1.生成一对不同的、足够大的素数p, q； 
2.计算 n = p*q； 
3.计算 f(n) = (p-1)(q-1), 同时对 p 和 q 严加保密；
4.找一个与 f(n)互质的数 e，且 1<e<f(n)。(e,n)作为公钥对，正式环境中取 65537。
5.计算 d，使得 de≡1 mod f(n)。这个公式也可以表达为 d ≡e-1 mod f(n)。 
6.私钥 KR=(d, n)。 
7.加密时，先将明文根据字典映射为一个整数 m，(类似于 base64 吧)，加密过程 为：C ≡ m^e mod n。
8.解密过程为：m ≡ C^d mod n。 
9.在将 m 根据字典即可转换为明文。

## 流程图

![image](https://private-user-images.githubusercontent.com/133975271/516134015-baa5d5a6-47fe-4e4f-8fdb-6afcb2c61611.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3NjM1MzkxMzUsIm5iZiI6MTc2MzUzODgzNSwicGF0aCI6Ii8xMzM5NzUyNzEvNTE2MTM0MDE1LWJhYTVkNWE2LTQ3ZmUtNGU0Zi04ZmRiLTZhZmNiMmM2MTYxMS5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjUxMTE5JTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI1MTExOVQwNzUzNTVaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT1kYjIzMzhiMTM5NmIwODA2NTk2YzU0ZDk0YmNiMTg3ZDQ5YjlmNGRhM2MxYmQzYTJiYjE0ZjczMzRlMzZkMjQxJlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCJ9.ZmREE8VrW_bWIYvLTo19LWRl5nxfC5N_x0STmv_M4Oo)

## 如何食用

首先切换到解密界面，点击生成密钥

![image](https://private-user-images.githubusercontent.com/133975271/516136208-6e2c3248-61fc-4f40-adb0-1e14b2f4e772.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3NjM1MzkxMzUsIm5iZiI6MTc2MzUzODgzNSwicGF0aCI6Ii8xMzM5NzUyNzEvNTE2MTM2MjA4LTZlMmMzMjQ4LTYxZmMtNGY0MC1hZGIwLTFlMTRiMmY0ZTc3Mi5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjUxMTE5JTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI1MTExOVQwNzUzNTVaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT00YmIxYTBkZGM2MmM4Y2VkMzgxZjVhYzIxYWMyMzQ5OTQ5ZWQ2ZWIwYjQ0YjJkNmFiNzg1NzFmMzViZGE1ZjMyJlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCJ9.2SBxd5-x_r3UOwPIPuO10XGgwKN7D9U0oGExElvQKwM)

可以发现在软件所在目录下生成了一对密钥，接着把public_key（公钥）发送给你的交流对象，private_key（私钥）自己保存

![image](https://private-user-images.githubusercontent.com/133975271/516137120-54037d85-b99d-4853-bf6f-66cda5b7e823.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3NjM1MzkxMzUsIm5iZiI6MTc2MzUzODgzNSwicGF0aCI6Ii8xMzM5NzUyNzEvNTE2MTM3MTIwLTU0MDM3ZDg1LWI5OWQtNDg1My1iZjZmLTY2Y2RhNWI3ZTgyMy5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjUxMTE5JTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI1MTExOVQwNzUzNTVaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT00NDJjZjk5NjYwMDI5NTBiOTFiYWYyM2RkNjY0NDc1ZjQ3ZGNjYzE4MmQ3ZDJlYjk1ODBmMzNjMDIyMzA4OGZlJlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCJ9.95LqlTvfQ6YIs-iHb0L_5tdIGfFStmYT2JBXhALKR0g)

若是双向通信，则需双方都生成一对密钥，然后交换公钥

### 开始通信

切换回加密界面，输入明文后点击加密，系统自动加载**对方的公钥**输出密文

<img width="601" height="303" alt="image-20251119160007223" src="https://github.com/user-attachments/assets/02a50c8a-156e-4390-ae87-8745b66550ca" />

点击复制密文，发送给你的通讯对象

来到解密界面，输入对方发来的密文，点击解密即可得到明文

<img width="599" height="263" alt="image-20251119160236488" src="https://github.com/user-attachments/assets/6fdeadab-e2ad-44d3-a6a5-b10a2ecc94de" />


