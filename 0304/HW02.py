with open('encoded.bin', 'rb') as f:
    data = f.read()

print("開始嘗試解密...")
print("-" * 30)

for key in range(0xA0, 0xB0): 
    decrypted_bytes = bytearray([b ^ key for b in data])
    
    try:
        text = decrypted_bytes.decode('utf-8')
        
        print(f"找到可能的金鑰 {hex(key)}！解密結果如下：")
        print(text)
        print("-" * 30)
        
    except UnicodeDecodeError:
        pass