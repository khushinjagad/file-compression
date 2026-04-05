def encode(data):
     encoding = ""
     i=0
     while i<len(data):
        count=1
        while i+1<len(data) and data[i]==data[i+1]:
                 i=i+1
                 count=count+1
        encoding+=str(count)+data[i]
        i=i+1
     return encoding

def decode(data):
    decoding = ""
    count = ""

    for char in data:
        if char.isdigit():
            count=count+char
        else:
            decoding = decoding+char*int(count)
            count=""
    return decoding

if __name__=="__main__":
    with open("input.txt","r") as file:
        text=file.read().strip()

    encoded=encode(text)
    print("Encoded text :",encoded)

    decoded = decode(encoded)
    print("Decoded text :" ,decoded)

    with open("output.txt","w") as file:
        file.write(decoded)
    print("decoded written as output file")


