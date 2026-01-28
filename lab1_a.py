#!/usr/bin/env python3

def main():
    print("Hello")
    name = input("Mikä on sinun nimesi? ").strip()
    if not name:
        name = "tuntematon"
    print(f"Hauska tavata, {name}!")

if __name__ == "__main__":
    main()
    
    