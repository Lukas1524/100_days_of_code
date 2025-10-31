import colorgram
main_colours = colorgram.extract('image.jpg',25)
colours = []
for colour in main_colours:
    r = colour.rgb.r
    g = colour.rgb.g
    b = colour.rgb.b

    colours.append((r,g,b))
