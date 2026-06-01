import sys
import qrcode

# this makes a qr code png from any text or url
# need the lib first: pip install qrcode[pil]


def make_qr(data, out="qr.png"):
    # box_size is how big, border is the white space around it
    qr = qrcode.QRCode(box_size=10, border=2)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(out)
    return out


def main():
    if len(sys.argv) < 2:
        print('usage: python qrgen.py "text or url" [output.png]')
        return
    data = sys.argv[1]
    # second arg is the file name, or default qr.png
    out = sys.argv[2] if len(sys.argv) > 2 else "qr.png"
    saved = make_qr(data, out)
    print(f"saved -> {saved}")


if __name__ == "__main__":
    main()
