import json
from PIL import Image,ImageDraw,ImageChops
from diagram import curve
from from_section import a,b
for item in json.load(open('samples.json')):
 H,D=item['H'],item['D']
 def mask(paths):
  img=Image.new('1',(D*4+1,H*4+1))
  for path in paths:ImageDraw.Draw(img).polygon([(round(4*x),round(4*y)) for x,y in path],1)
  return img
 profiles=[[(x,H-y) for x,y in item[name]] for name in ['profile','insert']]
 if H==480 and D==320:
  assert not ImageChops.difference(mask(profiles),mask([curve(a),curve(b)])).getbbox()
  print('Section match')
 img=mask(profiles)
 for x,y in item['pts']:
  if x>=0:assert not img.getpixel((round(4*x),round(4*y))),(x,y)
 assert not ImageChops.logical_and(mask(profiles[:1]),mask(profiles[1:])).getbbox()
 print(H,D,'clear')
