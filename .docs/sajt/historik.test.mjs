import {test} from 'node:test'
import assert from 'node:assert/strict'
import {mkdirSync,mkdtempSync,writeFileSync,rmSync} from 'node:fs'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {execFileSync} from 'node:child_process'
import {historik} from './historik.mjs'

test('dokument och delade bilder väljer rätt commit och bevarar meddelandet',async()=>{
  const cwd=mkdtempSync(join(tmpdir(),'sajt-historik-'))
  const git=(args,env={})=>execFileSync('git',args,{cwd,encoding:'utf8',env:{...process.env,...env},windowsHide:true})
  const commit=(date,message)=>{
    git(['add','.'])
    git(['-c','core.hooksPath=','commit','-m',message],{GIT_AUTHOR_DATE:date,GIT_COMMITTER_DATE:date})
    return git(['rev-parse','HEAD']).trim()
  }
  try{
    git(['init'])
    git(['config','user.name','Testförfattare'])
    git(['config','user.email','test@example.invalid'])
    git(['config','commit.gpgsign','false'])
    writeFileSync(join(cwd,'dokument.md'),'![Bild](bild.svg)')
    writeFileSync(join(cwd,'bild.svg'),'<svg/>')
    const first=commit('2026-01-01T10:00:00+01:00','Skapa dokument och bild')
    writeFileSync(join(cwd,'bild.svg'),'<svg>ändring</svg>')
    const message='Ändra bild <&>\n\nEtt fullständigt meddelande.'
    const image=commit('2026-02-01T12:34:56+01:00',message)
    writeFileSync(join(cwd,'annat.md'),'Orelaterad ändring')
    commit('2026-03-01T10:00:00+01:00','Ändra annat dokument')
    const last=historik(cwd)
    assert.equal((await last(['dokument.md'])).sha,first)
    assert.deepEqual(await last(['dokument.md','bild.svg']),{
      sha:image,date:'2026-02-01T12:34:56+01:00',author:'Testförfattare',message
    })
    assert.equal((await last(['bild.svg','dokument.md','bild.svg'])).sha,image)
    assert.equal(await last(['ospårad.svg']),null)
    writeFileSync(join(cwd,'bild.svg'),'Ocommitterat')
    assert.equal((await historik(cwd)(['dokument.md','bild.svg'])).sha,image)
    writeFileSync(join(cwd,'dokument.md'),'Ny dokumenttext')
    const document=commit('2026-04-01T10:00:00+02:00','Ändra dokument')
    assert.equal((await historik(cwd)(['dokument.md','bild.svg'])).sha,document)
    // Efter en rebase kan flera commits ha samma tidpunkt. Den senare på main gäller.
    writeFileSync(join(cwd,'bild.svg'),'<svg>samma sekund</svg>')
    const sameSecond=commit('2026-04-01T10:00:00+02:00','Ändra bild samma sekund')
    assert.equal((await historik(cwd)(['dokument.md','bild.svg'])).sha,sameSecond)
    // En gren som slås ihop räknas som merge-commiten. Commits på grenen och filer i undermappar räknas inte för sig.
    const main=git(['rev-parse','--abbrev-ref','HEAD']).trim()
    git(['switch','-c','gren'])
    mkdirSync(join(cwd,'bilder åäö'))
    writeFileSync(join(cwd,'bilder åäö','ny bild.svg'),'<svg/>')
    const branch=commit('2026-05-01T10:00:00+02:00','Lägg till bild på gren')
    git(['switch',main])
    git(['-c','core.hooksPath=','merge','--no-ff','-m','Slå ihop gren','gren'],{GIT_AUTHOR_DATE:'2026-05-02T10:00:00+02:00',GIT_COMMITTER_DATE:'2026-05-02T10:00:00+02:00'})
    const merge=git(['rev-parse','HEAD']).trim()
    const afterMerge=historik(cwd)
    assert.equal((await afterMerge(['bilder åäö/ny bild.svg'])).sha,merge)
    assert.notEqual(merge,branch)
    assert.equal((await afterMerge(['dokument.md','bild.svg'])).sha,sameSecond)
  }finally{
    rmSync(cwd,{recursive:true,force:true})
  }
})
