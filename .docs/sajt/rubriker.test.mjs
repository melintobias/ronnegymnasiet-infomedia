import {test} from 'node:test'
import assert from 'node:assert/strict'
import {execFileSync} from 'node:child_process'
import {rubrikId} from './rubriker.mjs'

const pandoc=markdown=>execFileSync('pandoc',['-f','gfm-gfm_auto_identifiers+footnotes','-t','html5','--wrap=none'],{input:markdown,encoding:'utf8',windowsHide:true})
const ids=html=>Array.from(html.matchAll(/<h[1-6] id="([^"]*)"/g),m=>m[1])

test('rubriker med emoji får samma id som på GitHub',()=>{
  const html=rubrikId(pandoc('# Titel\n\n## Exempel: kör och sväng 🛠️\n\n## Exempel 🛠️\n\n## Exempel 🛠️\n'))
  assert.deepEqual(ids(html),['titel','exempel-kör-och-sväng-\uFE0F','exempel-\uFE0F','exempel-\uFE0F-1'])
  assert.match(html,/<h2 id="exempel-kör-och-sväng-️">Exempel: kör och sväng 🛠️<\/h2>/)
})

test('id utan emoji blir desamma som på GitHub',()=>{
  // Samma rubriker som test_rubrikankare i .verktyg/tests/test_kontroller.py, en rubrik med fotnot, där GitHub räknar
  // fotnotens nummer, ett id som redan finns och rubriker med uttryckligt id, före och efter en rubrik med samma text.
  // Därefter ett uttryckligt id med enkla citattecken och blanktecken runt = och en rubrik i en HTML-kommentar, som inte
  // får något id.
  const markdown='# Hämta docker-lemp-v-2.x\n\n## Läs mer\n\n## Klasser och `objekt`\n\n## [Länk](x.md) i rubrik\n\n## Fråga 1: Vad är *HTML*?\n\n## snake_case och C++\n\n## Med not[^ref]\n\n## Del\n\n## Del\n\n## Del-1\n\n<h2 id="mitt-ankare">Uttrycklig rubrik</h2>\n\n## Eget\n\n<h2 id="eget">Eget id</h2>\n\n<h2 id="annat">Annat id</h2>\n\n## Annat\n\n<h2 id = \'enkel\'>Enkel</h2>\n\n## Enkel\n\n<!-- <h2>Kommentar</h2> -->\n\n## Kommentar\n\n[^ref]: Not.\n'
  assert.deepEqual(ids(rubrikId(pandoc(markdown))),
    ['hämta-docker-lemp-v-2x','läs-mer','klasser-och-objekt','länk-i-rubrik','fråga-1-vad-är-html','snake_case-och-c','med-not1',
      'del','del-1','del-1-1','mitt-ankare','eget-1','eget','annat','annat-1','enkel-1','kommentar'])
})
