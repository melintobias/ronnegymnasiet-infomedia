import {execFile,execFileSync} from 'node:child_process'
import {promisify} from 'node:util'

const run=promisify(execFile)

// Dela historiken för bilder som används av flera dokument. Git körs asynkront så att bygget kan fortsätta med Pandoc under tiden.
export function historik(cwd=process.cwd()){
  const shallow=execFileSync('git',['rev-parse','--is-shallow-repository'],{cwd,encoding:'utf8',windowsHide:true})
  if(shallow.trim()==='true'){
    throw Error('Bygget behöver fullständig Git-historik. Kör git fetch --unshallow.')
  }
  // Ordningen på main avgör vilken commit som är senast. Flera commits kan ha samma tidpunkt, till exempel efter en rebase.
  const order=new Map(execFileSync('git',['rev-list','--first-parent','HEAD'],{cwd,encoding:'utf8',maxBuffer:Infinity,windowsHide:true}).split('\n').filter(Boolean).map((sha,i)=>[sha,i]))
  const cache=new Map()
  const last=async p=>{
    const {stdout}=await run('git',['--literal-pathspecs','log','--first-parent','-1','--format=%H%x00%cI%x00%an%x00%B','HEAD','--',p],{cwd,encoding:'utf8',maxBuffer:Infinity,windowsHide:true})
    const [sha,date,author,message]=stdout.split('\0')
    return sha?{sha,date,author,message:message.trim()}:null
  }
  return async paths=>{
    const changes=(await Promise.all([...new Set(paths)].map(p=>{
      if(!cache.has(p)) cache.set(p,last(p))
      return cache.get(p)
    }))).filter(Boolean)
    return changes.reduce((latest,c)=>!latest||order.get(c.sha)<order.get(latest.sha)?c:latest,null)
  }
}
