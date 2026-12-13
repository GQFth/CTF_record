import base64
import zipfile

data = open(r'E:\ctf\reverse+crypto\[GDOUCTF 2023]Magic of Encoding\Magic_Of_Encoding.txt','r').read()

flag = []

zip_data = ''
for i in data.split('Zm'):
    try:
        if i:
            text = base64.b64decode(('Zm'+i).encode()).decode()
            if text not in flag:
                flag.append(text)
    except Exception as e:
        
        zip_data += i.replace('xhZ3tYZF9mYWtlX2ZsYWdfeER9','').replace('luZF9tZV9pZl95b3VfY2Fu','')

ans = base64.b64decode(zip_data.encode())

print(ans)