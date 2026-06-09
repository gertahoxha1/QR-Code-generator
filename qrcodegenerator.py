import qrcode
import image
qr = qrcode.QRCode(
    version=15,  # size of the QR code, higher number means bigger code
    box_size=10,  # size of each box in pixels
    # thickness of the border (default is 4, but we can increase it if we want a thicker border)
    border=5
)

data = '' # the data that we want to encode in the QR code, can be a URL, text, or any other string

qr.add_data(data)  # add the data to the QR code
qr.make(fit=True)
# create the image of the QR code
img = qr.make_image(fill="black", back_color="white")
img.save("test.png")  # save the image to a file
