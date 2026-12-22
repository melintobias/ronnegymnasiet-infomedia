import {spawn} from 'node:child_process'
import {createServer} from 'node:net'

// Pandoc körs som server, eftersom 300 separata processer tar en halv minut på Windows.
// Servern stöder inte Lua-filter, så commitbeskrivningarna körs fortfarande med vanlig Pandoc i commit.mjs.
export async function pandocServer(){
  const port=await new Promise((resolve,reject)=>{
    const s=createServer().once('error',reject).listen(0,'127.0.0.1',()=>{const {port}=s.address();s.close(()=>resolve(port))})
  })
  // +RTS -N låter servern använda alla kärnor. Utan det omvandlas samtidiga anrop ett i taget.
  const child=spawn('pandoc',['server','--port='+port,'--timeout=600','+RTS','-N','-RTS'],{windowsHide:true,stdio:['ignore','pipe','pipe']})
  // Visa allt utom startraden, som kommer vid varje bygge. Raden kan komma i flera delar.
  for(const stream of [child.stdout,child.stderr]){
    let rest=''
    const show=line=>{if(!/^Starting server on port \d+\.\.\.$/.test(line)) console.error(line)}
    stream.setEncoding('utf8').on('data',d=>{
      const lines=(rest+d).split(/\r?\n/)
      rest=lines.pop()
      lines.forEach(show)
    }).on('end',()=>{if(rest) show(rest)})
  }
  const exited=new Promise((_,reject)=>child.once('exit',code=>reject(Error('pandoc server avslutades med kod '+code))))
  exited.catch(()=>{})
  const url='http://127.0.0.1:'+port+'/batch'
  async function post(body){
    for(let i=0;;i++){
      try{
        const res=await fetch(url,{method:'POST',headers:{'content-type':'application/json',accept:'application/json'},body})
        if(!res.ok) throw Error('pandoc server: '+res.status+' '+await res.text())
        return await res.json()
      }catch(e){
        // Servern tar emot anslutningar först en stund efter att processen har startat.
        if(e.cause?.code!=='ECONNREFUSED'||i>=100||child.exitCode!==null) throw e
        await Promise.race([new Promise(r=>setTimeout(r,100)),exited])
      }
    }
  }
  return {
    // Omvandlar varje text med samma inställningar. Svaren kommer i samma ordning som texterna.
    async convert(texts,options){
      const results=await post(JSON.stringify(texts.map(text=>({...options,text}))))
      return results.map(({output,messages})=>{
        for(const m of messages) console.error('[pandoc '+m.verbosity+'] '+m.message)
        // Pandoc på kommandoraden avslutar utdata med en radbrytning, men servern gör det inte.
        return output+'\n'
      })
    },
    close(){child.kill()}
  }
}
