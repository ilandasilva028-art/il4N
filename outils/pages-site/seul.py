import re,base64
R='/home/user/il4N/site/';S='/tmp/claude-0/s/644115421627/scratchpad/pages/'
mime={'woff2':'font/woff2','webp':'image/webp'}
d=lambda f:'data:%s;base64,%s'%(mime[f.rsplit('.',1)[1]],base64.b64encode(open(R+f,'rb').read()).decode())
for f in('site-internet','flyers-menus','video'):
    h=open(R+f+'.html',encoding='utf8').read()
    css=re.sub(r'url\((fonts/[^)]+)\)',lambda m:'url(%s)'%d(m.group(1)),open(R+'style.css',encoding='utf8').read())+open(R+'pages.css',encoding='utf8').read()
    h=re.sub(r'<link rel="(preload|icon|apple-touch-icon|canonical)"[^>]*>','',h)
    h=h.replace('<link rel="stylesheet" href="style.css"><link rel="stylesheet" href="pages.css">','<style>'+css+'</style>')
    h=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>'+open(R+m.group(1),encoding='utf8').read()+'</script>',h)
    h=re.sub(r'src="(realisations/[^"]+)"',lambda m:'src="%s"'%d(m.group(1)),h)
    h=re.sub(r'href="/[^"]*"','href="#contenu"',h)
    open(S+'apercu-'+f+'.html','w',encoding='utf8').write(h);print(f,len(h)//1024,'Ko')
