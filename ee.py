#Program to eliminate repeated from a file
# creating the output file
outputFile = open('UpdatedFile.txt',"w")
inputFile = open('Repeated.txt',"r")
lines_seen_so_far =set()
for line in inputFile:
    if line not in lines_seen_so_far:
     outputFile.write(line)
     lines_seen_so_far.add(line)