import {execFile} from 'node:child_process'
import {promisify} from 'node:util'
import {fileURLToPath} from 'node:url'

const repo='https://github.com/melintobias/ronnegymnasiet-infomedia'
const run=promisify(execFile)
const filter=fileURLToPath(new URL('text-html.lua',import.meta.url))
const esc=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')

// Länka #42 till issuen eller PR:en och @namn till profilen, men inte i kod, länkar eller e-postadresser.
export function references(html){
  let skip=0
  return html.split(/(<[^>]*>)/).map(part=>{
    const tag=part.match(/^<(\/?)(a|code|pre)\b/)
    if(tag){skip+=tag[1]?-1:1;return part}
    if(part.startsWith('<')||skip) return part
    return part
      .replace(/(^|[^\w&/])#(\d+)\b/g,(_,pre,n)=>`${pre}<a href="${repo}/issues/${n}" rel="noopener" target="_blank">#${n}</a>`)
      .replace(/(^|[^\w./@])@([a-z\d](?:[a-z\d-]{0,38}))\b/gi,(_,pre,name)=>`${pre}<a href="https://github.com/${name}" rel="noopener" target="_blank">@${name}</a>`)
  }).join('')
}

// Rå HTML blir text i text-html.lua. Kryssrutor går inte att ändra, och uppgiftslistor utan punkter får role="list". Bilder ersätts med sin alternativtext.
// Osäkra länkar tas bort, liksom ankarlänkar som annars skulle tolkas som sidans egna adresser.
export function clean(html){
  return html
    .replace(/<input type="checkbox"/g,'<input type="checkbox" disabled=""')
    .replace(/<ul class="task-list">/g,'<ul class="task-list" role="list">')
    .replace(/<img [^>]*?alt="([^"]*)"[^>]*>/g,'$1').replace(/<img [^>]*>/g,'')
    .replace(/<a href="([^"]*)"/g,(_,href)=>/^(?:https?:|mailto:)/i.test(href)?`<a href="${href}"`:'<a')
    .replace(/<a href="(https?:[^"]*)"/gi,'<a rel="noopener" target="_blank" href="$1"')
}

// Titeln visas som text, som på GitHub. Beskrivningen omvandlas från GitHub-flavored Markdown.
export async function commitHtml(message,sha){
  const [title,...rest]=message.split('\n')
  // Behåll indraget på första raden, som kan inleda ett kodblock.
  const body=rest.join('\n').replace(/^\s*\n|\s+$/g,'')
  let html=''
  if(body){
    const job=run('pandoc',['-f','gfm+footnotes','--lua-filter',filter,'-t','html5','--wrap=none','--syntax-highlighting=none','--id-prefix=commit-'+sha.slice(0,7)+'-'],{windowsHide:true,maxBuffer:Infinity})
    job.child.stdin.end(body)
    html=clean((await job).stdout)
  }
  return {title:references(clean(esc(title))),body:references(html)}
}
