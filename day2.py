with open('my_text.txt','w') as f:
    data =f.write('My Tools are Python , Vscode')
with open('my_text.txt','r') as f:
    data = f.read()
    print(data)