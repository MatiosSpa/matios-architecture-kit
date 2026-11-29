"""Deterministic preview renderer for the native MATIOS sample subset.
Not the Draw.io engine; use export_drawio.py for authoritative exports.
"""
from pathlib import Path
import xml.etree.ElementTree as E
import html, re, math, textwrap, sys
from PIL import ImageFont
import cairosvg
ROOT=Path(__file__).resolve().parents[1]
def esc(v):return html.escape(str(v),quote=True)
def num(v,d=0):
 try:return float(v)
 except (ValueError,TypeError):return d
def st(s):return dict((x.split('=',1) if '=' in x else (x,'1')) for x in s.split(';') if x)
def render(p):
 tree=E.parse(p); model=tree.find('./diagram/mxGraphModel'); root=model.find('root'); bg=model.get('background','#FFFFFF');bg=bg if bg!='none' else '#FFFFFF'
 cells={};vals={}
 for o in root:
  c=o if o.tag=='mxCell' else o.find('mxCell')
  if c is None:continue
  i=o.get('id') or c.get('id');cells[i]=c;vals[i]=o.get('label',c.get('value',''))
 coords={}
 def geo(i):
  if i in coords:return coords[i]
  c=cells[i];g=c.find('mxGeometry'); a=[num(g.get(k)) if g is not None else 0 for k in ('x','y','width','height')];par=c.get('parent')
  if par in cells and par not in ('0','1'):
   q=geo(par);a[0]+=q[0];a[1]+=q[1]
  coords[i]=a;return a
 out=[];defs=[];edges=[];edge_text=[]
 def el(tag,**kw):return '<'+tag+' '+' '.join(f'{k.replace("_","-")}="{esc(v)}"' for k,v in kw.items() if v is not None)+'/>'
 def label(v,x,y,w,h,s,align=None):
  if not v:return ''
  v=html.unescape(re.sub('<[^>]+>','',re.sub(r'<br\s*/?>','\n',v,flags=re.I)))
  sz=num(s.get('fontSize'),12); color=s.get('fontColor','#334155');bold=int(num(s.get('fontStyle')))&1
  align=align or s.get('align','center'); spacing=num(s.get('spacingLeft'),num(s.get('spacing'),3))
  try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',max(1,round(sz)))
  except:font=ImageFont.load_default()
  lines=[]
  for line in v.splitlines():
   curr=''
   for word in line.split():
    cand=(curr+' '+word).strip()
    if curr and font.getlength(cand)>max(8,w-spacing*2):lines.append(curr);curr=word
    else:curr=cand
   lines.append(curr)
  if not lines:return ''
  lh=sz*1.2; start=y+sz if s.get('verticalAlign')=='top' else y+(h-len(lines)*lh)/2+sz*.92
  ax=x+spacing if align=='left' else (x+w-spacing if align=='right' else x+w/2);anchor={'left':'start','right':'end'}.get(align,'middle')
  return f'<text x="{ax}" y="{start}" font-family="Arial, DejaVu Sans, sans-serif" font-size="{sz}" fill="{esc(color)}" font-weight="{"700" if bold else "400"}" text-anchor="{anchor}">'+''.join(f'<tspan x="{ax}" dy="{0 if j==0 else lh}">{esc(l)}</tspan>' for j,l in enumerate(lines))+'</text>'
 def marker(col,typ,filled=True):
  if typ in ('none',''):return None
  id='a'+str(len(defs)); d='M0 0 L9 4 L0 8 Z' if typ not in ('open','openThin') else 'M0 0 L9 4 L0 8';
  defs.append(f'<marker id="{id}" viewBox="0 0 10 8" refX="9" refY="4" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="{d}" fill="{esc(col if filled and typ not in ("open","openThin") else bg)}" stroke="{esc(col)}" stroke-width="1"/></marker>');return f'url(#{id})'
 def point(g,typ):
  q=g.find(f'mxPoint[@as="{typ}"]') if g is not None else None
  return (num(q.get('x')),num(q.get('y'))) if q is not None else (0,0)
 def draw_edge(i,c,s):
  g=c.find('mxGeometry');a,b=c.get('source'),c.get('target'); arr=g.find('Array[@as="points"]') if g is not None else None
  way=[(num(q.get('x')),num(q.get('y'))) for q in arr] if arr is not None else []
  ga=geo(a) if a in cells else None;gb=geo(b) if b in cells else None
  ca=(ga[0]+ga[2]/2,ga[1]+ga[3]/2) if ga else point(g,'sourcePoint');cb=(gb[0]+gb[2]/2,gb[1]+gb[3]/2) if gb else point(g,'targetPoint')
  def side(rect,center,other):
   if not rect:return center
   dx,dy=other[0]-center[0],other[1]-center[1]
   if abs(dx)/max(rect[2],1)>=abs(dy)/max(rect[3],1):return (center[0]+math.copysign(rect[2]/2,dx),center[1])
   return (center[0],center[1]+math.copysign(rect[3]/2,dy))
  a0=side(ga,ca,way[0] if way else cb);b0=side(gb,cb,way[-1] if way else ca)
  if not way and ga and gb and abs(a0[0]-b0[0])>1 and abs(a0[1]-b0[1])>1:
   if abs(ca[0]-cb[0])>=abs(ca[1]-cb[1]):m=(a0[0]+b0[0])/2;way=[(m,a0[1]),(m,b0[1])]
   else:m=(a0[1]+b0[1])/2;way=[(a0[0],m),(b0[0],m)]
  pts=[a0,*way,b0];col=s.get('strokeColor','#52677F');width=num(s.get('strokeWidth'),1.5)
  d='M '+' L '.join(f'{x},{y}' for x,y in pts)
  if s.get('curved')=='1' and len(pts)>=3:d=f'M {pts[0][0]},{pts[0][1]} Q {pts[1][0]},{pts[1][1]} {pts[-1][0]},{pts[-1][1]}'
  edges.append(el('path',d=d,fill='none',stroke=col,stroke_width=width,stroke_linejoin='round',stroke_linecap='round',stroke_dasharray=s.get('dashPattern','6 4') if s.get('dashed')=='1' else None,marker_end=marker(col,s.get('endArrow','classic'),s.get('endFill','1')=='1'),marker_start=marker(col,s.get('startArrow','none'),s.get('startFill','1')=='1')))
  v=vals[i]
  if v:
   segs=[(math.hypot(y[0]-x[0],y[1]-x[1]),x,y) for x,y in zip(pts,pts[1:])]; length,x,y=max(segs,key=lambda e:e[0]);cx=(x[0]+y[0])/2;cy=(x[1]+y[1])/2;sz=num(s.get('fontSize'),11);w=min(280,max(22,len(v)*sz*.54+10));h=sz*1.3+2
   edge_text.append(el('rect',x=cx-w/2,y=cy-h/2,width=w,height=h,rx=3,fill=s.get('labelBackgroundColor',bg)))
   edge_text.append(label(v,cx-w/2,cy-h/2,w,h,s))
 for i,c in cells.items():
  if i in ('0','1'):continue
  s=st(c.get('style',''))
  if c.get('edge')=='1':draw_edge(i,c,s);continue
  if c.get('vertex')!='1' or 'group' in s:continue
  x,y,w,h=geo(i);fill=s.get('fillColor','none' if 'text' in s else '#FFFFFF');stroke=s.get('strokeColor','none' if 'text' in s else '#52677F');sw=num(s.get('strokeWidth'),1);opacity=num(s.get('opacity'),100)/100
  dash=s.get('dashPattern','6 4') if s.get('dashed')=='1' else None;rot=num(s.get('rotation'))
  if rot:out.append(f'<g transform="rotate({rot} {x+w/2} {y+h/2})">')
  if 'swimlane' in s:
   radius=min(10,w/10,h/10);hh=num(s.get('startSize'),34);out.append(el('rect',x=x,y=y,width=w,height=h,rx=radius,fill=s.get('swimlaneFillColor','none'),stroke=stroke,stroke_width=sw,stroke_dasharray=dash));out.append(el('rect',x=x+1,y=y+1,width=w-2,height=hh-1,rx=radius,fill=fill));out.append(label(vals[i],x,y,w,hh,s))
  elif 'ellipse' in s:out.append(el('ellipse',cx=x+w/2,cy=y+h/2,rx=w/2,ry=h/2,fill=fill,stroke=stroke,stroke_width=sw,opacity=opacity))
  elif 'text' not in s or fill!='none' or stroke!='none':
   rx=0 if s.get('rounded')!='1' else min(w/2,h/2,num(s.get('arcSize'),15)/2 if s.get('absoluteArcSize')=='1' else min(w,h)*num(s.get('arcSize'),15)/100)
   out.append(el('rect',x=x,y=y,width=w,height=h,rx=rx,fill=fill,stroke=stroke,stroke_width=sw,stroke_dasharray=dash,opacity=opacity))
  if 'swimlane' not in s:out.append(label(vals[i],x,y,w,h,s))
  if rot:out.append('</g>')
 # Crop using native diagram objects rather than the blank page extent.
 xs=[];ys=[]
 for i,c in cells.items():
  if c.get('vertex')=='1':
   x,y,w,h=geo(i);xs.extend([x,x+w]);ys.extend([y,y+h])
  if c.get('edge')=='1':
   g=c.find('mxGeometry')
   if g is not None:
    for q in g.iter('mxPoint'):xs.append(num(q.get('x')));ys.append(num(q.get('y')))
 x=min(xs,default=0)-24;y=min(ys,default=0)-24;w=max(xs,default=900)-x+24;h=max(ys,default=500)-y+24
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}"><defs>{"".join(defs)}</defs><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>{"".join(out+edges+edge_text)}</svg>'
 p.with_suffix('.svg').write_text(svg,encoding='utf-8');cairosvg.svg2png(bytestring=svg.encode(),write_to=str(p.with_suffix('.png')),output_width=round(min(1800,w*1.6)))
if __name__=='__main__':
 for p in sorted((ROOT/'samples').glob('*/*/architecture.drawio')):render(p)
