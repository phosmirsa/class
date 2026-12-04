from math import atan2, cos, sin
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas

INK = '#263E52'
BLUE = '#21618C'
RED = '#AC492F'
GREEN = '#277264'
GRAY = '#758593'
OUT = Path('build')

def line(canvas, x0, y0, x1, y1, color=INK, width=1):
    canvas.setStrokeColor(color)
    canvas.setLineWidth(width)
    canvas.line(x0,y0,x1,y1)

def arrow(canvas, x0, y0, x1, y1, color=INK, width=1):
    line(canvas,x0,y0,x1,y1,color,width)
    angle=atan2(y1-y0,x1-x0)
    for offset in (.48,-.48):
        line(canvas,x1,y1,x1-7*cos(angle+offset),y1-7*sin(angle+offset),color,width)

def label(canvas, x, y, value, color=INK):
    canvas.setFillColor(color)
    canvas.setFont('Helvetica',10)
    canvas.drawString(x,y,value)

def rectangle(canvas,x,y,w,h,fill):
    canvas.setStrokeColor(INK)
    canvas.setFillColor(fill)
    canvas.setLineWidth(.8)
    canvas.rect(x,y,w,h,stroke=1,fill=1)

canvas=Canvas(str(OUT/'figure-oblique.pdf'),pagesize=(234,135))
rectangle(canvas,29,7,114,84,'#EAF1F6')
arrow(canvas,17,49,205,49,GRAY)
arrow(canvas,86,2,86,126,GRAY)
arrow(canvas,86,49,169,82,BLUE,2)
arrow(canvas,86,49,118,112,RED,2)
label(canvas,208,45,'y')
label(canvas,83,127,'z')
label(canvas,174,78,'F',BLUE)
label(canvas,122,112,'v',RED)
label(canvas,75,35,'O')
canvas.save()

canvas=Canvas(str(OUT/'figure-double-shear.pdf'),pagesize=(370,123))
rectangle(canvas,66,25,161,24,'#DCEAF4')
rectangle(canvas,147,49,155,26,'#F6E6DF')
rectangle(canvas,66,75,161,24,'#DCEAF4')
rectangle(canvas,181,16,15,92,'#FAFAFA')
canvas.setDash(4,2)
line(canvas,161,49,215,49,RED,1.25)
line(canvas,161,75,215,75,RED,1.25)
canvas.setDash()
arrow(canvas,65,37,15,37,BLUE,1.5)
arrow(canvas,65,87,15,87,BLUE,1.5)
arrow(canvas,303,62,349,62,BLUE,1.5)
label(canvas,19,18,'F/2',BLUE)
label(canvas,19,96,'F/2',BLUE)
label(canvas,346,71,'F',BLUE)
label(canvas,218,43,'S1',RED)
label(canvas,218,78,'S2',RED)
canvas.save()

canvas=Canvas(str(OUT/'figure-buckling-regimes.pdf'),pagesize=(352,133))
arrow(canvas,28,23,332,23,GRAY)
arrow(canvas,28,23,28,121,GRAY)
canvas.setDash(3,2)
line(canvas,95,23,95,99,GRAY,.7)
line(canvas,157,23,157,75,GRAY,.7)
canvas.setDash()
line(canvas,28,99,95,99,BLUE,2.2)
line(canvas,95,99,157,75,RED,2.2)
last=(157,75)
for x in range(158,326):
    y=23+52*(157/x)**2
    line(canvas,*last,x,y,GREEN,2.2)
    last=(x,y)
label(canvas,34,119,'stress')
label(canvas,286,7,'slenderness')
label(canvas,89,9,'Ls')
label(canvas,151,9,'Lp')
label(canvas,39,106,'1',BLUE)
label(canvas,119,104,'2',RED)
label(canvas,211,71,'3',GREEN)
canvas.save()
