from main import processCMD

print("Jarvis text mode is ON. Type a command, or type `quit` to stop")

while True:
    c = input("You: ")
    if c == "quit":
        break
    processCMD(c)