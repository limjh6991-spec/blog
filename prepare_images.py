import os
import shutil
import glob

# Source (Artifacts) and Destination
ARTIFACTS_DIR = r"C:\Users\hanyo\.gemini\antigravity\brain\84d0c930-4448-4e08-b2d3-f7f54738a753"
DEST_DIR = r"d:\dev\blog\4_Preview"

os.makedirs(DEST_DIR, exist_ok=True)

# Mapping: Partial filename -> Target filename
image_mapping = {
    "yangji_landscape_intro": "yangji_landscape_intro.png",
    "pork_bulgogi_grill": "pork_bulgogi_grill.png",
    "modern_country_house_exterior": "modern_country_house_exterior.png",
    "bright_living_room": "bright_living_room.png",
    "terrace_forest_view": "terrace_forest_view.png"
}

print("Preparing images...")

for partial_name, target_name in image_mapping.items():
    # Find file matching the pattern in artifacts
    pattern = os.path.join(ARTIFACTS_DIR, f"{partial_name}*.png")
    files = glob.glob(pattern)
    
    if files:
        # Take the first match (usually the most recent if unique enough)
        src_file = files[0]
        dst_file = os.path.join(DEST_DIR, target_name)
        shutil.copy2(src_file, dst_file)
        print(f"Copied & Renamed: {os.path.basename(src_file)} -> {target_name}")
    else:
        print(f"Warning: Source image for '{partial_name}' not found in artifacts.")

print("Image preparation complete.")
