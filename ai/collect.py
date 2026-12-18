import requests
from camera import capture, save_image

KEYS = {"1": "yellow", "2": "blue", "3": "green", "4": "grey"}

def main():
    print("1=yellow  2=blue  3=green  4=grey  q=quit")
    while True:
        key = input("> ").strip().lower()

        if key == "q":
            break
        if key not in KEYS: 
            print("Unknown key")
            continue

        label = KEYS[key]
        try:
            path = save_image(capture(), label)
            print(f"Saved {path}")
        except requests.RequestException as e:
            print(f"Camera problem {e}")

if __name__ == "__main__":
    main()