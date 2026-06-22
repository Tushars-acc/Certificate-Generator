import pandas as pd
from PIL import Image, ImageDraw, ImageFont
import smtplib
import os
#------------------------------
NAME_POSITION = (542, 355) # name x,y
CERT_TYPE = (144, 423) # certificate type x,y
CLG = (153,388) # college name x,y

FONT_PATH = "times.ttf" # font file path
FONT_SIZE = 23 # font size
#------------------------------
def generate_certificate(name, cert_type, college_name):
    img = Image.open("C:\\Users\\rpadm\\Downloads\\certi.jpeg")
    draw = ImageDraw.Draw(img)
    
    font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
    
    
    draw.text(NAME_POSITION, name, fill=(0,49,81), font=font)
    draw.text(CERT_TYPE, cert_type.title(), fill=(0,49,81), font=font)
    draw.text(CLG, college_name, fill=(0,49,81), font=font)  

    filename = f"C:\\Users\\rpadm\\OneDrive\\Desktop\\Tushar\\Certificates\\{name}_{college_name}_try.pdf"
    img.save(filename)

    return filename

def main():
    if not os.path.exists("C:\\Users\\rpadm\\OneDrive\\Desktop\\Tushar\\Certificates"):
        os.makedirs("C:\\Users\\rpadm\\OneDrive\\Desktop\\Tushar\\Certificates")

    df = pd.read_excel("C:\\Users\\rpadm\\OneDrive\\Desktop\\Tushar\\SampleCertificate.xlsx")

    for _, row in df.iterrows():
        name = row["Name of the Participant"]
        cert_type = row["Title of the Abstract "]
        college_name = row["Name of the College"]  

        cert_path = generate_certificate(name, cert_type, college_name)
        print(cert_path)
        
    
    print("Done")


if __name__ == "__main__":
    main()


