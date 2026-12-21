// Kör med node .docs/sajt/bygg.mjs från repots rot.
import {execFile, execFileSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {readFileSync, writeFileSync} from 'node:fs'
import {posix as path} from 'node:path'
import {promisify} from 'node:util'

async function asset(file, sha){
  const url='https://cdn.jsdelivr.net/npm/'+file
  const res=await fetch(url)
  if(!res.ok) throw Error(url+': '+res.status)
  const bytes=Buffer.from(await res.arrayBuffer())
  const got=createHash('sha256').update(bytes).digest('base64')
  if(got!==sha) throw Error(url+': fel SHA-256 '+got)
  return bytes.toString().replaceAll('</script','<\\/script')
}
const hl='@highlightjs/cdn-assets@11.13.0/'
const [MERMAID,js,ps,nginx,light,dark]=await Promise.all([
  asset('mermaid@11.17.2/dist/mermaid.min.js','WB7X10vZBI0OOpE2OSfXLvIpQtdyJUayf3zCnjU5Drg='),
  asset(hl+'highlight.min.js','BjBKXeHT+ltdQCnmA2sIPQYenwI/J+HunMA6UE+pKro='),
  asset(hl+'languages/powershell.min.js','nLwkevgGIoc1WwO7c63Q0JB51fY50OB0u8DuzfFEW3s='),
  asset(hl+'languages/nginx.min.js','h98wMq5Rdc7pmlEXzQmpHfJIZUzeTzfQ7+Y4IENAuFk='),
  asset(hl+'styles/github.min.css','Oppd74ucMR5a5Dq96FxjEzGF7tTw2fZ/6ksAqDCM8GY='),
  asset(hl+'styles/github-dark.min.css','nyCNAiECsdDHrr/s2OQsp5l9XeY2ZJ0rMepjCT2AkBk=')
])

const read=f=>readFileSync(f,'utf8').replaceAll('\r','')
const run=promisify(execFile)
const args=['-f','gfm+footnotes','-t','html5','--wrap=none','--syntax-highlighting=none']
const paths=execFileSync('git',['ls-files','-z','*.md'],{encoding:'utf8'}).split('\0').filter(Boolean)
const queue=paths.values(), docs={}, images={}
async function worker(){
  for(const p of queue){
    const raw=read(p), text=raw.replace(/^---\n[\s\S]*?\n---\n/,'')
    const tag=raw.match(/^typ: (.+)$/m)?.[1] || (p.includes('/kod/')?'Kod':p.endsWith('README.md')?'Översikt':'Dokument')
    const title=text.match(/^# (.+)$/m)?.[1]?.replace(/\[([^\]]+)\]\([^)]+\)/g,'$1').replaceAll('`','')||path.basename(p)
    const block=raw.match(/^---\n[\s\S]*?\n---\n/)?.[0]||''
    const licens=block.match(/^licens: (.+)$/m)?.[1]
    // Varje författare är en listpost med fälten namn, github och roll. metadata.py kontrollerar formatet.
    const personer=block.match(/^författare:\n((?: .*\n)+)/m)?.[1].split(/^  - /m).slice(1)
      .map(post=>Object.fromEntries(Array.from(post.matchAll(/^ *(namn|github|roll): (.+)$/gm),m=>[m[1],m[2].trim()])))
    docs[p]={title,tag,licens,personer} // Behåll Git-ordningen oavsett när Pandoc blir klart.
    const job=run('pandoc',args,{windowsHide:true,maxBuffer:Infinity})
    job.child.stderr.pipe(process.stderr)
    // Dollartecken i länkar, som [$effect](https://…/$effect), är inte matematik. Kod i länktexten lämnas orörd.
    job.child.stdin.end(text.replace(/\[[^\]\n]*\]\(https?:[^)\s]*\)/g,link=>link.replace(/`[^`]*`|\$/g,x=>x==='$'?'\\$':x)))
    docs[p].html=(await job).stdout
    for(const [,src] of docs[p].html.matchAll(/<img [^>]*?src="([^"]+)"/g)){
      if(/^(https?:|data:)/.test(src)) continue
      const file=path.join(path.dirname(p),decodeURIComponent(src))
      if(file.startsWith('../')) throw Error(file)
      const ext=path.extname(file).slice(1)
      images[file]??='data:image/'+({svg:'svg+xml',jpg:'jpeg'}[ext]||ext)+';base64,'+readFileSync(file,'base64')
    }
  }
}
await Promise.all(Array.from({length:6},worker))
const json=x=>JSON.stringify(x).replaceAll('<','\\u003c')
const parts={
  IKON:'data:image/svg+xml;base64,'+readFileSync('.docs/sajt/ikon.svg','base64'),
  MERMAID, HLJS:js+ps+nginx,
  HLJSCSS:light+'\n.dark{\n'+dark+'}\n',
  DATA:'const D='+json(docs)+', images='+json(images)+';\n'
}
const dir='.docs/sajt/'
writeFileSync(dir+'dokumentation.html',read(dir+'mall-dok.html.in').replace(/\/\*(\w+)\*\//g,(match,key)=>parts[key]??match))
console.log(paths.length,'dokument,',Object.keys(images).length,'bilder')
