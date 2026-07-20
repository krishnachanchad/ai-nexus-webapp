import urllib.parse
import random
import cv2
import numpy as np

def get_style_prompt_addition(style):
    styles = {
        'ghibli': 'in the majestic style of Studio Ghibli, vibrant anime watercolor, detailed background, Hayao Miyazaki art, masterpiece',
        'disney': 'in the cute style of Disney Pixar 3D animation, vivid colors, octane render, unreal engine 5, magical lighting',
        'greyscale': 'black and white pencil sketch, dark noir lighting, high contrast shading, monochromatic masterpiece',
        'cyberpunk': 'cyberpunk 2077 style, neon lights, synthwave, futuristic, dark sci-fi aesthetic, reflections',
        'fantasy': 'epic fantasy oil painting, greg rutkowski style, dramatic lighting, magical atmosphere, intricate details',
        'none': ''
    }
    return styles.get(style.lower(), '')

def generate_image_url(prompt, style):
    style_addition = get_style_prompt_addition(style)
    full_prompt = f"{prompt}, {style_addition}" if style_addition else prompt
    
    # Use Pollinations AI for quick unauthenticated text-to-image generation
    encoded_prompt = urllib.parse.quote(full_prompt)
    seed = random.randint(1, 1000000)
    
    url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?seed={seed}&nologo=true&width=800&height=800"
    return url

def process_image_filter(input_path, output_path, style):
    # Read image using OpenCV
    img = cv2.imread(input_path)
    if img is None:
        raise ValueError("Could not read the uploaded image.")

    style = style.lower()
    
    if style == 'greyscale' or style == 'noir sketch':
        # Greyscale sketch effect
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        inv = cv2.bitwise_not(gray)
        blur = cv2.GaussianBlur(inv, (21, 21), 0)
        sketch = cv2.divide(gray, 255 - blur, scale=256)
        cv2.imwrite(output_path, sketch)
        
    elif style == 'ghibli' or style == 'watercolor':
        # Watercolor / Anime-esque effect
        res = cv2.stylization(img, sigma_s=60, sigma_r=0.6)
        # Enhance colors slightly
        hsv = cv2.cvtColor(res, cv2.COLOR_BGR2HSV)
        hsv[:,:,1] = cv2.multiply(hsv[:,:,1], 1.2) # Increase saturation
        out = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
        cv2.imwrite(output_path, out)
        
    elif style == 'disney' or style == 'cartoon':
        # Edge preserving filter for a cartoon look
        color = cv2.bilateralFilter(img, 9, 250, 250)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        blur = cv2.medianBlur(gray, 7)
        edges = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 2)
        cartoon = cv2.bitwise_and(color, color, mask=edges)
        cv2.imwrite(output_path, cartoon)
        
    elif style == 'cyberpunk':
        # Cyberpunk neon effect (Color shift)
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        # Shift hue towards blues and purples
        hsv[:,:,0] = (hsv[:,:,0] + 30) % 180
        # Boost saturation
        hsv[:,:,1] = np.clip(hsv[:,:,1] * 1.5, 0, 255).astype(np.uint8)
        out = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
        # Add contrast
        alpha = 1.2
        beta = 10
        out = cv2.convertScaleAbs(out, alpha=alpha, beta=beta)
        cv2.imwrite(output_path, out)
        
    else:
        # Default fallback, just save
        cv2.imwrite(output_path, img)

