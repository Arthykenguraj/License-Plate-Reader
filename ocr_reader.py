import easyocr

class PlateReader:
    def __init__(self):
        self.reader = easyocr.Reader(['en'])
    
    def read_plate(self, plate_image):
        result = self.reader.readtext(plate_image)
        return result