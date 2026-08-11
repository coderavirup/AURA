from modules.planner import process

print("========== AURA ==========\n")

while True:

    prompt = input("You : ")

    if prompt.lower() == "exit":
        print("AURA : Goodbye!")
        break

    print("\nThinking...\n")

    reply = process(prompt)

    print("AURA :", reply)
    print()