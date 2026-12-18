from pathlib import Path
from datetime import datetime
import requests

DATA_DIR = Path(__file__).resolve().parent / "data"
LABELS = {"yellow", "blue", "green", "grey"}
CAMERA_URL = "http://sorter-cam.local"

def save_image(image_bytes: bytes, label: str, weight: float | None = None) -> Path:    
    if label not in LABELS:
        return ValueError(f"Unknown label {label!r}, expected one of {sorted(LABELS)}")
    
    folder = DATA_DIR / label
    folder.mkdir(parents=True, exist_ok=True)

    stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S-%f")[:-3] 
    name = f"{stamp}_{weight:.1f}g.jpg" if weight is not None else f"{stamp}.jpg"

    path = folder / name
    path.write_bytes(image_bytes)
    return path



def capture(timeout: float = 5.0) -> bytes:
    url = f"{CAMERA_URL}/capture"
    r = requests.get(url, timeout=timeout).raise_for_status()

    r = requests.get(url, timeout=timeout)
    r.raise_for_status()
    return r.content
    
