from pathlib import Path
p=Path('guide');p.mkdir(exist_ok=True)
for f in ['diagram.py','from_section.py','model.html','check.cjs','geometry_test.cjs','test_section.py','verify2.cjs','acoustic.py']:
 s=Path(f).read_text(encoding='utf-8-sig').replace("require('./three.min.js')","require('../three.min.js')").replace("readFileSync('three.min.js'","readFileSync('../three.min.js'").replace("parent/'.aclibs'","parent.parent/'.aclibs'")
 if f=='diagram.py':
  s=s.replace('(174,40),(174,26.75,163.25,16,150,16)','(174,166),(174,109,77,16,34,16)').replace('(115,96,154,99,154,167)','(106,96,154,135,154,167)').replace("txt(92,52,'Камера',10,ink,True,'mm')","line(curve([(174,166),(174,109,77,16,34,16)]),teal,2.4)").replace("txt(92,65,'за динамиком',8,ink,False,'mm')","txt(73,61,'Камера',9,ink,True,'mm')").replace('(110,101,15)','(106,107,28)').replace('Скруглённый профиль','С направляющей')
 if f=='model.html':s=s.replace('DEXP FC-2130</h1>','DEXP FC-2130</h1><p>Камера с направляющей</p>').replace('FC2130-draft','FC2130-guide')
 (p/f).write_text(s,encoding='utf8')
