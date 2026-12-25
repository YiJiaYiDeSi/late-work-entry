import os
TEXT = "My alarm clock filed for overtime, my shoes unionized, and traffic held a meeting about me specifically."
def main():
    assert len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w").write(TEXT + "\n")
    print(TEXT)
if __name__ == "__main__":
    main()
