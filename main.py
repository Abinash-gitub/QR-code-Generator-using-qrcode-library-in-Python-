'''
We are going to use Python Library - QRcode to and 
convert url to QR.
'''
import qrcode
url = input("Enter Your URL : ")
filename = input("Filename you want to save it as :")
if not (filename.endswith(".png")):
    filename = filename + ".png"

img = qrcode.make(url)
img.save(filename)