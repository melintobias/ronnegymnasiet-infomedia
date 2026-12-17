// Bygger dokumentation.html från mall-dok.html.in och repots Markdown-filer.
// Kör med node .docs/prototyper/bygg.mjs från repots rot. Kräver Node.js 18 eller senare och Pandoc 3.13.
// Mermaid och highlight.js hämtas från npm via jsDelivr och kontrolleras mot SHA-256.
import {execFileSync, spawn} from 'node:child_process'
import {createHash} from 'node:crypto'
import {readFileSync, writeFileSync, existsSync} from 'node:fs'
import {posix as path} from 'node:path'
const read = f => readFileSync(f,'utf8').replaceAll('\r','')
const HLJS='https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.13.0/'
const assets={
  mermaid:['https://cdn.jsdelivr.net/npm/mermaid@11.17.2/dist/mermaid.min.js','581ed7d74bd9048d0e3a91363927d72ef22942d7722546b27f7cc29e35390eb8'],
  hljs:[HLJS+'highlight.min.js','06304a5de1d3fa5b5d4029e6036b083d061e9f023f27e1ee9cc03a504fa92aba'],
  powershell:[HLJS+'languages/powershell.min.js','9cbc247af8062287355b03bb73add0d09079d5f639d0e074bbc0eecdf1445b7b'],
  nginx:[HLJS+'languages/nginx.min.js','87df3032ae5175cee99a5117cd09a91df248654cde4f37d0efe638204340b859'],
  light:[HLJS+'styles/github.min.css','3a9a5def8b9c311e5ae43abde85c63133185eed4f0d9f67fea4b00a8308cf066'],
  dark:[HLJS+'styles/github-dark.min.css','9f208d022102b1d0c7aebfecd8e42ca7997d5de636649d2b31ea63093d809019'],
}
const fetched=Object.fromEntries(await Promise.all(Object.entries(assets).map(async([name,[url,sha]])=>{
  const res=await fetch(url)
  if(!res.ok)throw Error(url+': '+res.status)
  const bytes=Buffer.from(await res.arrayBuffer()),got=createHash('sha256').update(bytes).digest('hex')
  if(got!==sha)throw Error(url+': fel SHA-256 '+got)
  return [name,bytes.toString('utf8')]
})))
const paths = execFileSync('git',['ls-files','-z','*.md'],{encoding:'utf8'}).split('\0').filter(Boolean)
const photos = {}, docs = {}
let cursor=0
async function worker(){
  while(cursor<paths.length){
    const p=paths[cursor++], raw=read(p)
    const text=raw.replace(/^---\n[\s\S]*?\n---\n/,'')
    const tag=raw.match(/^typ: (.+)$/m)?.[1] || (p.includes('/kod/')?'Kod':p.endsWith('README.md')?'Översikt':'Dokument')
    const title=text.match(/^# (.+)$/m)?.[1]?.replace(/\[([^\]]+)\]\([^)]+\)/g,'$1').replaceAll('`','')||p.split('/').at(-1)
    const html=await new Promise((ok,fail)=>{
      const child=spawn('pandoc',['-f','gfm+footnotes','-t','html5','--wrap=none','--syntax-highlighting=none'],{windowsHide:true})
      let out=''
      child.stdout.setEncoding('utf8').on('data',s=>out+=s)
      child.stderr.pipe(process.stderr)
      child.on('error',fail).on('close',code=>code?fail(Error(p)):ok(out))
      child.stdin.end(text)
    })
    for (const [,src] of html.matchAll(/<img [^>]*?src="([^"]+)"/g)){
      if (/^(https?:|data:)/.test(src))continue
      const file=path.join(path.dirname(p),decodeURIComponent(src))
      if (!existsSync(file)||file.startsWith('../'))throw Error(file)
      const ext=path.extname(file).slice(1)
      photos[file]??='data:image/'+({svg:'svg+xml',jpg:'jpeg'}[ext]||ext)+';base64,'+readFileSync(file).toString('base64')
    }
    docs[p]={title,tag,html}
  }
}
await Promise.all(Array.from({length:6},worker))
const data=JSON.stringify(Object.fromEntries(paths.map(p=>[p,docs[p]]))).replaceAll('<','\\u003c')
const content='const D='+data+', images='+JSON.stringify(photos)+';\n'
console.log(paths.length,'dokument,',Object.keys(photos).length,'bilder')
const script=s=>s.replaceAll('</script','<\\/script')
const mermaid=script(fetched.mermaid)
const hljs=script(fetched.hljs+fetched.powershell+fetched.nginx)
const hljsCss=fetched.light+'\n@media(prefers-color-scheme:dark){\n'+fetched.dark+'}\n'
writeFileSync('.docs/prototyper/dokumentation.html',read('.docs/prototyper/mall-dok.html.in').replace('/*HLJSCSS*/',()=>hljsCss).replace('/*HLJS*/',()=>hljs).replace('/*MERMAID*/',()=>mermaid).replace('/*DATA*/',()=>content))
