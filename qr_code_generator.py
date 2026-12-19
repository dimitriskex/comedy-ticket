import qrcode
from PIL import Image

# 1. Βάλε το link του φακέλου σου (Google Drive)
link = "file:///C:/Users/kecha/Desktop/Laeris/ok.html"

# 2. Δημιουργία QR Code
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,  # Επιτρέπει να μπει εικόνα στη μέση
    box_size=10,
    border=4,
)

qr.add_data(link)
qr.make(fit=True)

# Χρυσό QR σε σκούρο μπλε φόντο
img = qr.make_image(fill_color="#D4AF37", back_color="#1A1A2E").convert("RGB")

# 3. Προσθήκη φωτογραφίας στο κέντρο
logo = Image.open("friend.jpg")  # Βεβαιώσου ότι το όνομα και η κατάληξη ταιριάζουν

basewidth = 80
wpercent = basewidth / float(logo.size[0])
hsize = int(float(logo.size[1]) * float(wpercent))
logo = logo.resize((basewidth, hsize), Image.Resampling.LANCZOS)

pos = ((img.size[0] - logo.size[0]) // 2, (img.size[1] - logo.size[1]) // 2)
img.paste(logo, pos)

# 4. Αποθήκευση
img.save("ticket_qr_with_face.png")
print("Έτοιμο! Το QR αποθηκεύτηκε.")