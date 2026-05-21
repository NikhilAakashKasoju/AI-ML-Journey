file = open("log.txt", "w")
file.write("Model Training Started")
file.close()

file = open("log.txt", "a")
file.write("\nModel Training Finished")
file.close()