from argvs import *
from PIL import Image
from logging import *
class shell_tools:
    def __init__(self):
        self.thingy=1
    class image:
        def resize():
            try:
                input_file = sys.argv[2]
                output_file = sys.argv[3]
                new_width = int(sys.argv[4])
                new_height = int(sys.argv[5])

                img = Image.open(input_file)
                resized = img.resize((new_width, new_height))
                resized.save(output_file)
                print(f"✅ Image resized and saved to '{output_file}'")
            except Exception as e:
                print(f"❌ Error: {e}")
                print("Usage: python resize_tool.py resize input.jpg output.jpg 200 300")
        def crop(self):
            input_file = sys.argv[2]
            output_file = sys.argv[3]
            left = int(sys.argv[4])
            upper = int(sys.argv[5])
            right = int(sys.argv[6])
            lower = int(sys.argv[7])

            img = Image.open(input_file)
            resized = img.crop((left, upper, right, lower))
            resized.save(output_file)
