"""Print the fridge confession and save it when the output path is writable."""

ENTRY = "Mia, I ate 'DO NOT TOUCH' at 2 a.m. Now every hum sounds guilty."

if __name__ == "__main__":
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as output:
            output.write(ENTRY)
    except OSError:
        pass
