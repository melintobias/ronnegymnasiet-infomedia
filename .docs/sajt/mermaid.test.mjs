import {test} from 'node:test'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
import {readFileSync} from 'node:fs'
import {runInNewContext} from 'node:vm'
import {build} from 'esbuild'

// Testa samma webbläsarpaket och inställningar som webbplatsen använder.
const bundle=await build({entryPoints:['.docs/sajt/mermaid.mjs'],bundle:true,write:false,format:'iife',platform:'browser',target:'es2022'})
const context={console,TextEncoder,TextDecoder,setTimeout,clearTimeout,URL}
const window=runInNewContext('globalThis.window=globalThis',context)
runInNewContext(bundle.outputFiles[0].text,context)
const setup=readFileSync('.docs/sajt/mall-dok.html.in','utf8').match(/^const setupMermaid=(.+)$/m)[1]
const files=execFileSync('git',['ls-files','-z','*.md'],{encoding:'utf8'}).split('\0').filter(Boolean)
const diagrams=files.flatMap(file=>Array.from(readFileSync(file,'utf8').matchAll(/^```mermaid\s*\r?\n([\s\S]*?)^```/gm),m=>({file,source:m[1]})))

test('Alla spårade Mermaid-diagram i ljust och mörkt tema',async t=>{
  assert.ok(diagrams.length>0)
  const counts={}
  for(const {source} of diagrams){
    const type=source.trim().split(/\s/)[0]
    counts[type]=(counts[type]||0)+1
  }
  t.diagnostic(JSON.stringify(counts))
  // Temana ska bara byta färger. Storleken ska vara densamma i ljust och mörkt tema.
  const sizes=[]
  for(const dark of [false,true]){
    runInNewContext('('+setup+')()',{window,pageRoot:{classList:{contains:()=>dark}}})
    for(const [i,{file,source}] of diagrams.entries()){
      const {svg,warnings}=await window.mermaid.render('test'+i,source)
      assert.match(svg,/<svg\b/,file)
      assert.ok(!/NaN|Infinity/.test(svg),file)
      assert.equal(warnings?.length||0,0,file+': '+JSON.stringify(warnings))
      const size=svg.match(/viewBox="([^"]*)"/)?.[1]
      if(dark) assert.equal(size,sizes[i],file+': storleken skiljer mellan temana')
      else sizes[i]=size
    }
  }
})
