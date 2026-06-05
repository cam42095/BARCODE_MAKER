import barcode
from barcode.writer import ImageWriter
from PIL import Image, ImageDraw, ImageFont #this is a great code for replacing worn barcodes that you cannot get replacements for easily, that's why I made it, this is for barcodes going onto buisiness card sized paper, to be carried in wallet

def create_exact_cm_label(number_string, label_title, sub_text, symbology='code128', filename='YOURFILE.png'): #Can use code128 for variable-length numbers, or UPC/EAN for retail barcodes
    # 1. Convert centimeters to pixels at 300 DPI (approx 118.11 pixels per cm)
    pixels_per_cm = 300 / 2.54
   
    canvas_width = int(9.5 * pixels_per_cm)   # ~1122 pixels wide
    canvas_height = int(5.5 * pixels_per_cm)  # ~650 pixels tall
    
    # 2. Configure the writer object directly with metric dimensions
    writer = ImageWriter()
    writer.module_height = 10.0  # 10mm = Exactly 1.0 centimeter tall
    writer.module_width = 0.18   # Thickness adjusted to footprint 10 digits to ~3.0 cm wide
    writer.quiet_zone = 2.0      # Smaller margin for a smaller card
    writer.font_size = 7         # Compact text size for the numbers underneath the bars
    writer.text_distance = 2.0   
    writer.write_text = True     
    
    # 3. Initialize and render the barcode
    BarcodeClass = barcode.get_barcode_class(symbology)
    b_code = BarcodeClass(number_string, writer=writer)
    barcode_img = b_code.render()
    
    # 4. Create the final crisp white canvas
    final_label = Image.new("RGB", (canvas_width, canvas_height), "white")
    draw = ImageDraw.Draw(final_label)
    
    # 5. Load scaled-down fonts for the compact ID card layout
    try:
        title_font = ImageFont.truetype("arial.ttf", 36)  # Scaled down from 80
        sub_font = ImageFont.truetype("arial.ttf", 16)    # Scaled down from 40
    except IOError:
        title_font = ImageFont.load_default()
        sub_font = ImageFont.load_default()
        print("Note: Custom font not found, using default system font.")
        
    # 6. Add the Title Text (Centered horizontally, pushed near the top edge)
    text_width = draw.textlength(label_title, font=title_font)
    text_x = (canvas_width - text_width) // 2
    text_y = 60 # 60 pixels down from top
    draw.text((text_x, text_y), label_title, fill="black", font=title_font)
    
    # 7. Paste the Barcode (Centered horizontally and vertically)
    barcode_x = (canvas_width - barcode_img.width) // 2
    barcode_y = 230  # Perfectly spaces it below the title
    final_label.paste(barcode_img, (barcode_x, barcode_y))
    
    # 8. Add the Disclaimer Text BELOW the barcode
    barcode_bottom = barcode_y + barcode_img.height
    
    sub_text_width = draw.textlength(sub_text, font=sub_font)
    sub_text_x = (canvas_width - sub_text_width) // 2
    text_y_sub = barcode_bottom + 30  # Tightened padding for the smaller canvas
    
    draw.text((sub_text_x, text_y_sub), sub_text, fill="black", font=sub_font)
    
    # 9. Save the final high-res printable image
    final_label.save(filename, dpi=(300, 300))
    print(f"\nSuccess! Perfect 9.5cm x 5.5cm ID card saved as: {filename}")

# --- CONFIGURATION ---
YOUR_NUMBER = "000000000"        
LABEL_HEADER = "Your Card" 
DISCLAIMER = "Please present this card to the cashier each time you make a tax exempt purchase"
CHOSEN_FORMAT = "code128"         

create_exact_cm_label(YOUR_NUMBER, LABEL_HEADER, DISCLAIMER, CHOSEN_FORMAT)