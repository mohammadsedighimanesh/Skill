import sys
sys.path.append(r'C:\ProgramData\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\Modules')
import DaVinciResolveScript as d
U=open(r'C:\scratch\uuid.txt').read().split('|')[0]
res=d.scriptapp('Resolve','localhost',8.0,U); assert res
pm=res.GetProjectManager(); p=pm.GetCurrentProject(); assert p.GetName().startswith('E001_B018_T04_Finish'),p.GetName()
