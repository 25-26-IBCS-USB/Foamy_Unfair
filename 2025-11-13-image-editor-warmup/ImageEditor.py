from graphics import*
from button import*
import random

def bound(n):
    if (n > 255):
        return 255
    elif (n < 0):
        return 0
    else:
        return n
        
def brighten(myImg):
    for i in range(myImg.getWidth()):
        for j in range(myImg.getHeight()):
            pix = myImg.getPixel(i, j)
            r, g, b = pix[0], pix[1], pix[2]
            #BRIGHTEN BELOW
            r += 20
            g += 20
            b += 20
            myImg.setPixel(i, j, color_rgb(bound(r),bound(g),bound(b)))
def darken(myImg):
    for i in range(myImg.getWidth()):
        for j in range(myImg.getHeight()):
            pix = myImg.getPixel(i, j)
            r, g, b = pix[0], pix[1], pix[2]
            #DARKEN BELOW
            r -= 20
            g -= 20
            b -= 20
            myImg.setPixel(i, j, color_rgb(bound(r),bound(g),bound(b)))

def blurr(myImg):
    pixels = []
    for i in range(myImg.getWidth()):
        pixels.append([])
        for j in range(myImg.getHeight()):
            totR = 0
            totG = 0
            totB = 0
            for k in range(-2,3):
                for l in range(-2,3):
                    if (i + k < 0) or (i + k > 499):
                        break
                    if (j + l < 0) or (j + l > 450):
                        break
                    pix = myImg.getPixel(i + k, j + l)
                    totR += pix[0]
                    totG += pix[1]
                    totB += pix[2]
            r, g, b = totR//25, totG//25, totB//25
            pixels[i].append(color_rgb(r, g, b))
    for i in range(myImg.getWidth()):
        for j in range(myImg.getHeight()):
            myImg.setPixel(i, j, pixels[i][j])
          
def onlyBlue(myImg):
    for i in range(myImg.getWidth()):
        for j in range(myImg.getHeight()):
            pix = myImg.getPixel(i,j)
            r, g, b = pix[0], pix[1], pix[2]
            if b > r * 3 and r < 150:
                pass #myImg.setPixel(i, j, color_rgb(avg, avg, avg))
            else:
                avg = (r + g + b) // 3
                myImg.setPixel(i, j, color_rgb(avg, avg, avg))

def polarize(n):
    if(n < 127.5):
        return bound(n - 20)
    else:
        return bound(n + 20)
       
def contrast(myImg):
    for i in range(myImg.getWidth()):
        for j in range(myImg.getHeight()):
            pix = myImg.getPixel(i, j)
            r, g, b = pix[0], pix[1], pix[2]
            #CONTRAST BELOW
            r = polarize(r)
            g = polarize(g)
            b = polarize(b)
            myImg.setPixel(i, j, color_rgb(r,g,b))

                        
def shift(myImg):
    for i in range(myImg.getWidth()):
        for j in range(myImg.getHeight()):
            pix = myImg.getPixel(i, j)
            r, g, b = pix[0], pix[1], pix[2]            
            myImg.setPixel(i, j, color_rgb(g,b,r))
            
def main():

    win = GraphWin("Image Editor", 800, 600)
    sh = Button(win, "Show", Point(150, 40), 45)
    hi = Button(win, "Hide", Point(300, 40), 45)
    close = Button(win, "Quit", Point(150, 560), 45)
    bright = Button(win, "Brighten", Point(720, 50), 45)
    dark = Button(win, "Darken", Point(720, 150), 45)
    blur = Button(win, "Blur", Point(720, 250), 45)
    cont = Button(win, "Contrast", Point(720, 350), 45)
    filt = Button(win, "Filter", Point(720, 450), 45)
    oB = Button(win, "only Blue", Point(720, 550), 45)

    myImg = Image(Point(400,300), "daisyBlank.png")

    m = win.getMouse()
    while True:
        if close.isClicked(m):
            break
        if sh.isClicked(m):
            myImg.undraw()
            myImg.draw(win)
        if hi.isClicked(m):
            myImg.undraw()
        if dark.isClicked(m):
            darken(myImg)
        if bright.isClicked(m):
            brighten(myImg)
        if blur.isClicked(m):
            blurr(myImg)
        if cont.isClicked(m):
            contrast(myImg)
        if filt.isClicked(m):
            shift(myImg)
        if oB.isClicked(m):
            onlyBlue(myImg)
        m = win.getMouse()

    win.close()
    
if __name__ == "__main__":
    main()
