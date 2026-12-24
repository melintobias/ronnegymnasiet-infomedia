// Kör med node .docs/sajt/bygg.mjs från repots rot.
import {execFileSync} from 'node:child_process'
import {createHash} from 'node:crypto'
import {mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync} from 'node:fs'
import {posix as path} from 'node:path'
import {historik} from './historik.mjs'
import {commitHtml} from './commit.mjs'
import {pandocServer} from './pandoc.mjs'
import {rubrikId} from './rubriker.mjs'
import {build} from 'esbuild'
import sharp from 'sharp'

const lastChange=historik()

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
const bundle=await build({entryPoints:['.docs/sajt/mermaid.mjs'],bundle:true,write:false,format:'iife',platform:'browser',target:'es2022',minify:true})
const MERMAID=bundle.outputFiles[0].text.replaceAll('</script','<\\/script')
const [js,ps,nginx,light,dark]=await Promise.all([
  asset(hl+'highlight.min.js','BjBKXeHT+ltdQCnmA2sIPQYenwI/J+HunMA6UE+pKro='),
  asset(hl+'languages/powershell.min.js','nLwkevgGIoc1WwO7c63Q0JB51fY50OB0u8DuzfFEW3s='),
  asset(hl+'languages/nginx.min.js','h98wMq5Rdc7pmlEXzQmpHfJIZUzeTzfQ7+Y4IENAuFk='),
  asset(hl+'styles/github.min.css','Oppd74ucMR5a5Dq96FxjEzGF7tTw2fZ/6ksAqDCM8GY='),
  asset(hl+'styles/github-dark.min.css','nyCNAiECsdDHrr/s2OQsp5l9XeY2ZJ0rMepjCT2AkBk=')
])

// PNG blir förlustfri WebP, som är ungefär hälften så stor. Behåll PNG om den ändå är mindre.
// Omvandlingen tar en stund, så resultatet sparas i en cache som inte versionshanteras. Nyckeln är bildens
// innehåll, inställningarna och sharps versioner. Filer som bygget inte längre använder tas bort efteråt.
const cacheDir='.docs/sajt/.cache/webp/', used=new Set()
mkdirSync(cacheDir,{recursive:true})
const webpOptions={lossless:true,effort:6}
async function image(file){
  const ext=path.extname(file).slice(1).toLowerCase(), bytes=readFileSync(file)
  const uri=(type,b)=>'data:image/'+type+';base64,'+b.toString('base64')
  if(ext!=='png') return uri({svg:'svg+xml',jpg:'jpeg'}[ext]||ext,bytes)
  const key=createHash('sha256').update(JSON.stringify([webpOptions,sharp.versions])).update(bytes).digest('hex')+'.webp'
  used.add(key)
  let webp
  try{webp=readFileSync(cacheDir+key)}catch{
    webp=await sharp(bytes).webp(webpOptions).toBuffer()
    writeFileSync(cacheDir+key,webp)
  }
  return webp.length<bytes.length?uri('webp',webp):uri('png',bytes)
}

const read=f=>readFileSync(f,'utf8').replaceAll('\r','')
const paths=execFileSync('git',['ls-files','-z','*.md'],{encoding:'utf8'}).split('\0').filter(Boolean)
const docs={}, images={}, texts=[]
for(const p of paths){
  const raw=read(p), text=raw.replace(/^---\n[\s\S]*?\n---\n/,'')
  const tag=raw.match(/^typ: (.+)$/m)?.[1] || (p.includes('/kod/')?'Kod':p.endsWith('README.md')?'Översikt':'Dokument')
  const title=text.match(/^# (.+)$/m)?.[1]?.replace(/\[([^\]]+)\]\([^)]+\)/g,'$1').replaceAll('`','')||path.basename(p)
  const block=raw.match(/^---\n[\s\S]*?\n---\n/)?.[0]||''
  const licens=block.match(/^licens: (.+)$/m)?.[1]
  // Varje författare är en listpost med fälten namn, github och roll. metadata.py kontrollerar formatet.
  const personer=block.match(/^författare:\n((?: .*\n)+)/m)?.[1].split(/^  - /m).slice(1)
    .map(post=>Object.fromEntries(Array.from(post.matchAll(/^ *(namn|github|roll): (.+)$/gm),m=>[m[1],m[2].trim()])))
  docs[p]={title,tag,licens,personer}
  // Dollartecken i länkar, som [$effect](https://…/$effect), är inte matematik. Kod i länktexten lämnas orörd.
  texts.push(text.replace(/\[[^\]\n]*\]\(https?:[^)\s]*\)/g,link=>link.replace(/`[^`]*`|\$/g,x=>x==='$'?'\\$':x)))
}
// Dokumenten skickas i sex delar samtidigt, så att servern kan använda flera kärnor.
const pandoc=await pandocServer()
// Rubrikernas id sätts i rubriker.mjs.
const options={from:'gfm-gfm_auto_identifiers+footnotes',to:'html5',wrap:'none','syntax-highlighting':'none'}
const size=Math.ceil(texts.length/6)
const html=(await Promise.all(Array.from({length:Math.ceil(texts.length/size)},(_,i)=>pandoc.convert(texts.slice(i*size,(i+1)*size),options)))
  .finally(()=>pandoc.close())).flat().map(rubrikId)
await Promise.all(paths.map(async(p,i)=>{
  // Kryssrutor i uppgiftslistor går inte att ändra, som på GitHub. Listan saknar punkter och behöver därför
  // role="list", annars kan Safari tappa listsemantiken.
  docs[p].html=html[i].replaceAll('<input type="checkbox"','<input type="checkbox" disabled=""')
    .replaceAll('<ul class="task-list">','<ul class="task-list" role="list">')
  const dependencies=[p]
  for(const [,src] of docs[p].html.matchAll(/<img [^>]*?src="([^"]+)"/g)){
    if(/^(?:[a-z][a-z\d+.-]*:|\/\/)/i.test(src)) continue
    const file=path.join(path.dirname(p),decodeURIComponent(src.replaceAll('&amp;','&').split(/[?#]/)[0]))
    if(file.startsWith('../')) throw Error(file)
    images[file]??=image(file)
    dependencies.push(file)
  }
  docs[p].changed=await lastChange(dependencies)
}))
// Spara varje commit en gång, även när den gäller flera dokument.
const commits={}
for(const doc of Object.values(docs)){
  const c=doc.changed
  if(c) commits[c.sha]??={date:c.date,author:c.author,message:c.message}
  doc.changed=c?.sha
}
// Lika många Pandoc-processer åt gången som för dokumenten.
const pending=Object.entries(commits).values()
await Promise.all(Array.from({length:6},async()=>{
  for(const [sha,{message,...c}] of pending) commits[sha]={...c,...await commitHtml(message,sha)}
}))
for(const file in images) images[file]=await images[file]
for(const f of readdirSync(cacheDir)) if(!used.has(f)) rmSync(cacheDir+f)
// Det dyslexivänliga typsnittet bäddas in, så att sidan fungerar offline. Webbläsaren avkodar det först när det används.
// Alla webbläsare som sidan stöder läser WOFF2, så reservfilerna i WOFF tas bort.
const fontDir='.docs/sajt/node_modules/@fontsource/opendyslexic/'
const TYPSNITT='/* OpenDyslexic, Copyright (c) 2012-2019 Abbie Gonzalez, Reserved Font Name OpenDyslexic, SIL Open Font License 1.1: https://openfontlicense.org/ */\n'+
  ['latin.css','latin-italic.css'].map(f=>read(fontDir+f)).join('\n')
  .replace(/, url\(\.\/files\/[^)]+\.woff\) format\('woff'\)/g,'')
  .replace(/url\(\.\/(files\/[^)]+\.woff2)\)/g,(m,file)=>'url(data:font/woff2;base64,'+readFileSync(fontDir+file,'base64')+')')
const json=x=>JSON.stringify(x).replaceAll('<','\\u003c')
const parts={
  IKON:'data:image/svg+xml;base64,'+readFileSync('.docs/sajt/ikon.svg','base64'),
  // Sidhuvudet visar samma märke som ikonen, men färgas med sidans tema i stället för systemets.
  MARKE:read('.docs/sajt/ikon.svg').match(/<path[^>]*\/>/)[0],
  MERMAID, HLJS:js+ps+nginx, TYPSNITT,
  HLJSCSS:light+'\n.dark{\n'+dark+'}\n',
  DATA:'const D='+json(docs)+', images='+json(images)+', commits='+json(commits)+';\n'
}
const dir='.docs/sajt/'
writeFileSync(dir+'dokumentation.html',read(dir+'mall-dok.html.in').replace(/\/\*(\w+)\*\//g,(match,key)=>parts[key]??match))
console.log(paths.length,'dokument,',Object.keys(images).length,'bilder')
