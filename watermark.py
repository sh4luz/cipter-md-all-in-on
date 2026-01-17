import cv2
import numpy as np
import sys

def add_invisible_watermark(input_path, output_path):
    try:
        # 1. පින්තූරය කියවගන්නවා
        img = cv2.imread(input_path)
        if img is None:
            return

        h, w = img.shape[:2]

        # 2. වොටර්මාක් එක හදනවා (CIPHER-MD කියලා)
        # අපි මේක හදන්නේ "Noise" (ඉරි කෑලි) විදිහට. එතකොට Scan එකට අහුවෙනවා.
        watermark = np.zeros((h, w), dtype=np.uint8)
        
        # ෆොන්ට් සයිස් එක ෆොටෝ එකේ ප්‍රමාණයට හැදෙනවා
        font = cv2.FONT_HERSHEY_SIMPLEX
        scale = min(w, h) / 500
        thickness = int(scale * 3)

        # මැදට වෙන්න නම ලියනවා
        text = "CIPHER-MD"
        text_size = cv2.getTextSize(text, font, scale, thickness)[0]
        text_x = (w - text_size[0]) // 2
        text_y = (h + text_size[1]) // 2

        # සුදු පාටින් නම ලියනවා (Mask එකක් විදිහට)
        cv2.putText(watermark, text, (text_x, text_y), font, scale, 255, thickness)

        # 3. Noise ජෙනරේට් කරනවා
        noise = np.random.randint(0, 255, (h, w), dtype=np.uint8)
        
        # අකුරු තියෙන තැන විතරක් Noise ඉතුරු කරනවා
        text_noise = cv2.bitwise_and(noise, noise, mask=watermark)
        text_noise_colored = cv2.cvtColor(text_noise, cv2.COLOR_GRAY2BGR)

        # 4. ඔරිජිනල් ෆොටෝ එකට මුසු කරනවා (Blend)
        # 0.03 (3%) විතරක් දානවා. එතකොට ඇහැට පේන්නෙ නෑ, හැබැයි Scan එකට පේනවා.
        output = cv2.addWeighted(img, 1.0, text_noise_colored, 0.03, 0)

        # Save කරනවා
        cv2.imwrite(output_path, output)

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 2:
        add_invisible_watermark(sys.argv[1], sys.argv[2])