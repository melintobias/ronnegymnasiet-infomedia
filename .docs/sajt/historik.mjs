import {execFile,execFileSync} from 'node:child_process'
import {promisify} from 'node:util'

const run=promisify(execFile)

// Hela historiken läses med ett enda git log, eftersom varje ny process tar tid, särskilt på Windows.
// Git körs asynkront så att bygget kan fortsätta med Pandoc under tiden.
export function historik(cwd=process.cwd()){
  const shallow=execFileSync('git',['rev-parse','--is-shallow-repository'],{cwd,encoding:'utf8',windowsHide:true})
  if(shallow.trim()==='true'){
    throw Error('Bygget behöver fullständig Git-historik. Kör git fetch --unshallow.')
  }
  // Commits listas i ordningen på main, nyast först. Den första commit som ändrar en fil är filens senaste ändring.
  // Flera commits kan ha samma tidpunkt, till exempel efter en rebase, så ordningen avgör och inte tidpunkten.
  // Med --first-parent jämförs en merge-commit med sin första förälder, precis som git log -- <fil>.
  const changes=run('git',['-c','core.quotePath=false','log','--first-parent','--diff-merges=first-parent','--no-renames','-z','--name-only',
    '--format=%x01%H%x00%cI%x00%an%x00%B%x02','HEAD'],{cwd,encoding:'utf8',maxBuffer:Infinity,windowsHide:true}).then(({stdout})=>{
    const latest=new Map()
    for(const [order,entry] of stdout.split('\x01').slice(1).entries()){
      const [head,files='']=entry.split('\x02')
      const [sha,date,author,message]=head.split('\0')
      if(!/^[\da-f]{40}$/.test(sha)) throw Error('Oväntad utdata från git log: '+head.slice(0,80))
      const change={sha,date,author,message:message.trim(),order}
      for(const file of files.split('\0').map(f=>f.replace(/^\n/,'')).filter(Boolean)){
        if(!latest.has(file)) latest.set(file,change)
      }
    }
    return latest
  })
  return async paths=>{
    const latest=await changes
    const found=paths.map(p=>latest.get(p)).filter(Boolean)
    if(!found.length) return null
    const {order,...change}=found.reduce((a,b)=>b.order<a.order?b:a)
    return change
  }
}
