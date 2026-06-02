import os
#setting up variables, going to our working directory
os.chdir("C:\\Users\\Graham\\Downloads\\Arena Championship 12 Decklists\\UW High Noon")
print("Current directory now:" , os.getcwd())
w = open('decks.csv', 'w')
w.write('Pilot;Number;Name;\n')
idx = 1
replacement = ";"

# Start of Main Loop
for filename in os.listdir(os.getcwd()):
    # Where am I?
    print(filename)
    # Make sure I don't do anything with the file I want to write to
    if(filename == "decks.csv"):
        continue
    # Cut off the file extension
    name = filename[:-4]
    print(name)
    # In each file we're going line by line to format our csv
    with open(filename, 'r') as f:
        # We're gonna see what line we're stopping at.
        x=0
        for line in filename:
            # Get the line
            line = f.readline()
            # Insert the delimiter betweenn the number and the card name
            line = replacement + line[:idx] + replacement + line[idx+1:]
            # Put the name at the front of the line
            line = name + line
            # ensure that we've got our delimiter and a newline at the end
            line = line.replace("\n", replacement) + "\n"
            # Which line are we on?
            x = x + 1
            # write the line to the file
            w.write(line)
        # This number should be something in the 30s but it's only in the teens
        print(x)
w.close()