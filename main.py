'''
We are goig to use a python lib to generate qrcode
'''

import qrcode

url = input("Enter your url: ")
filename = input("File name you want to save it as: ")
filename = filename+".png"

if not(filename.endswith(".png")):
    filename=filename+".png"

imj = qrcode.make(url)

imj.save(filename)