operation = input("Enter operation (compress/decompress): ")
text = input("Enter string: ")

if operation == "compress":
    if len(text) == 0:
        print(text)
        print("Compression ratio: 0.00%")
    else:
        compressed = ""
        i = 0
        
        while i < len(text):
            char = text[i]
            count = 1
            
            # Count consecutive characters
            while i + count < len(text) and text[i + count] == char:
                count += 1
            
            compressed += char + str(count)
            i += count
        
        # Only use compression if it's shorter
        if len(compressed) < len(text):
            ratio = ((len(text) - len(compressed)) / len(text)) * 100
            print(compressed)
            print(f"Compression ratio: {ratio:.2f}%")
        else:
            print(text)
            print("Compression ratio: 0.00%")

elif operation == "decompress":
    decompressed = ""
    i = 0
    
    while i < len(text):
        char = text[i]
        i += 1
        
        # Get the count
        count_str = ""
        while i < len(text) and text[i].isdigit():
            count_str += text[i]
            i += 1
        
        count = int(count_str)
        decompressed += char * count
    
    print(decompressed)