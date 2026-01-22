import pandas as pd
from textblob import TextBlob
from PIL import Image, ImageDraw
import ctypes
import os

# 1. Configuration: Define your Mood-Color Mapping
MOOD_COLORS = {
    "positive": (255, 223, 128), # Soft Yellow
    "neutral": (135, 206, 235),  # Sky Blue
    "negative": (45, 52, 71)      # Deep Dark Grey
}

def analyze_mood(log_file):
    """Reads logs and returns an average polarity score (-1 to 1)."""
    df = pd.read_csv(log_file)
    # Combining all text entries for the day
    full_text = " ".join(df['entry'].astype(str))
    analysis = TextBlob(full_text)
    return analysis.sentiment.polarity

def generate_wallpaper(score, output_path="wallpaper.png"):
    """Creates a gradient image based on the sentiment score."""
    width, height = 1920, 1080
    image = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(image)

    # Determine color based on score
    if score > 0.1:
        base_color = MOOD_COLORS["positive"]
    elif score < -0.1:
        base_color = MOOD_COLORS["negative"]
    else:
        base_color = MOOD_COLORS["neutral"]

    # Create a simple vertical gradient
    for y in range(height):
        # Slightly vary the color brightness for a gradient effect
        r = max(0, min(255, int(base_color[0] * (1 - y/height * 0.2))))
        g = max(0, min(255, int(base_color[1] * (1 - y/height * 0.2))))
        b = max(0, min(255, int(base_color[2] * (1 - y/height * 0.2))))
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    image.save(output_path)
    return os.path.abspath(output_path)

def set_wallpaper(path):
    """Sets the desktop wallpaper (Windows version)."""
    ctypes.windll.user32.SystemParametersInfoW(20, 0, path, 3)

# --- Execution ---
if __name__ == "__main__":
    # Create a dummy log file if it doesn't exist for testing
    if not os.path.exists("daily_log.csv"):
        with open("daily_log.csv", "w") as f:
            f.write("entry\nI had a very productive and happy day today!")

    mood_score = analyze_mood("daily_log.csv")
    print(f"Detected Mood Score: {mood_score}")
    
    img_path = generate_wallpaper(mood_score)
    set_wallpaper(img_path)
    print("Wallpaper updated successfully!")