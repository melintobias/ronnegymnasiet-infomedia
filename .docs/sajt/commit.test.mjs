import {test} from 'node:test'
import assert from 'node:assert/strict'
import {commitHtml} from './commit.mjs'

const sha='0123456789abcdef0123456789abcdef01234567'

test('titeln visas som text med länkade referenser',async()=>{
  const {title,body}=await commitHtml('Merge pull request #12 from @exempel/gren <b>',sha)
  assert.match(title,/<a href="https:\/\/github.com\/melintobias\/ronnegymnasiet-infomedia\/issues\/12" rel="noopener" target="_blank">#12<\/a>/)
  assert.match(title,/<a href="https:\/\/github.com\/exempel" rel="noopener" target="_blank">@exempel<\/a>/)
  assert.match(title,/&lt;b&gt;/)
  assert.equal(body,'')
})

test('beskrivningen blir Markdown utan rå HTML, bilder eller osäkra länkar',async()=>{
  const {body}=await commitHtml([
    'Titel','','## Rubrik','','- **fet** #3','','- [x] klar','','`#4 @kod`','',
    '<script>alert(1)</script>','','![Alt](https://example.com/a.png)','','[x](javascript:alert(1))',
    '','Se not[^1] och [ankare](#rubrik).','','[^1]: Not.','','Co-authored-by: A <a@example.com>'
  ].join('\n'),sha)
  assert.match(body,/<h2 id="commit-0123456-rubrik">Rubrik<\/h2>/)
  assert.match(body,/<strong>fet<\/strong> <a href="[^"]*\/issues\/3" rel="noopener" target="_blank">#3<\/a>/)
  assert.match(body,/<input type="checkbox" disabled="" checked="" \/>/)
  assert.match(body,/<code>#4 @kod<\/code>/)
  assert.match(body,/&lt;script&gt;/)
  assert.doesNotMatch(body,/<img|javascript:|github.com\/example|href="#/)
  assert.match(body,/Alt/)
})
