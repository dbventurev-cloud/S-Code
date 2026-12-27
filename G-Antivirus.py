print("G Antivirus Start")
print("Scanning...")
danger = ["virus", "malware", "trojan", "ransomware","spyware","medusa","akira","lockbit","clop","qilin"]
file_name = input("Enter file name to scan: ")
found = False
for word in danger:
    if word in file_name.lower():
        print("WARNING! Dangerous:", word)
        found = True
if not found:
    print("File is SAFE")
print("Scan Finish")
