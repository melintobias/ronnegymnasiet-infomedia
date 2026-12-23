import {test} from 'node:test'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
import {rubrikId} from './rubriker.mjs'

const pandoc=markdown=>execFileSync('pandoc',['-f','gfm+footnotes','-t','html5','--wrap=none'],{input:markdown,encoding:'utf8',windowsHide:true})
const ids=html=>Array.from(html.matchAll(/<h[1-6] id="([^"]*)"/g),m=>m[1])

test('rubriker med emoji får samma id som på GitHub',()=>{
  const html=rubrikId(pandoc('# Titel\n\n## Exempel: kör och sväng 🛠️\n\n## Exempel 🛠️\n\n## Exempel 🛠️\n'))
  assert.deepEqual(ids(html),['titel','exempel-kör-och-sväng-\uFE0F','exempel-\uFE0F','exempel-\uFE0F-1'])
  assert.match(html,/<h2 id="exempel-kör-och-sväng-️">Exempel: kör och sväng 🛠️<\/h2>/)
})

test('id utan emoji blir desamma som Pandocs',()=>{
  const markdown='# A & B `c<d>`\n\n## Å, ä och ö!\n\n## snake_case – 2.0\n\n## A & B `c<d>`\n\n## Med [länk](x.md) och *betoning*[^1]\n\n[^1]: Not.\n'
  const html=pandoc(markdown)
  assert.deepEqual(ids(rubrikId(html)),ids(html))
})
