head=open('head_style.txt').read()
html='<!doctype html><html lang="sr-Cyrl"><head><meta charset="utf-8">'+head+'</head><body><div id="stage">'+open('body.html').read()+'</div><script src="data.js"></script><script>'+open('main.js').read()+'\n'+open('logo.js').read()+'\n'+open('render_fn.js').read()+'</script></body></html>'
open('index.html','w').write(html)
