c=open('common_logo.js').read()
html='<!doctype html><html lang="sr-Cyrl"><head><meta charset="utf-8"><title>Ep6</title>\n'+open('head_style.txt').read()+open('extra_style.txt').read()+'</head>\n'+open('body.html').read()+'\n<script>\n'+open('main.js').read()+'\n'+c+'\n'+open('render_fn.js').read()+'\n</script></body></html>'
open('index.html','w').write(html)
