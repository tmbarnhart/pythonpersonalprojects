# ask for file name
name = input("Enter file name: ")
if len(name) < 1:
    name = "mbox-short.txt"
# open the file
handle = open(name)
# create dictionary
counts = {}
# loop through file
for line in handle:
    line = line.rstrip()
  
# check for "From "
    if not line.startswith("From "):
        continue
# extract email
    words = line.split()

# count email
    email = words[1]
    counts[email] = counts.get(email, 0) + 1
# find max
    bigcount = None
    bigemail = None
    for email, count in counts.items():
        if bigcount is None or count > bigcount:
            bigemail = email
            bigcount = count

# print result
print(bigemail, bigcount)