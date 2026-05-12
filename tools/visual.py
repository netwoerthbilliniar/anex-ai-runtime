from PIL import Image, ImageDraw

def create_visual(topic):
    img = Image.new('RGB', (500, 300), color='black')
    draw = ImageDraw.Draw(img)

    draw.text((50, 130), f"Visual: {topic}", fill='cyan')

    img.save("outputs/visual.png")
    return "Visual created: visual.png"