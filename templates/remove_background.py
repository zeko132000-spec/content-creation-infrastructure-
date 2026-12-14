# إزالة خلفية صورة باستخدام rembg
# الاستخدام: python remove_background.py input.jpg output.png
import sys
from rembg import remove
from PIL import Image

remove(Image.open(sys.argv[1])).save(sys.argv[2])
print("تم:", sys.argv[2])
