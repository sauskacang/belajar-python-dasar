teman = ["ambon", "gatot", "akbar", "roti"]

for i in range(len(teman)) : 
    print(f"teman ke -{i+1} {teman[i]}")

teman.append(input("masukkan tambahan temann anda : "))
for i in range(len(teman)) : 
    print(f"teman ke -{i+1} {teman[i]}")