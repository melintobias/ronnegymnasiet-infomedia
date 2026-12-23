// Rubrikerna får samma id som på GitHub, så att länkarna i dokumenten når sina rubriker på båda ställena.
// Pandocs gfm_auto_identifiers ersätter emoji med deras namn, till exempel hammer_and_wrench, vilket GitHub inte gör.
// Algoritmen motsvarar rubrikankare i .verktyg/gemensamt.py: gemener, bara bokstäver, tecken som kombineras, siffror,
// understreck, bindestreck och mellanslag, där mellanslag blir bindestreck. Dubbletter får -1, -2 och så vidare.
const entities={amp:'&',lt:'<',gt:'>',quot:'"',apos:"'",nbsp:'\u00a0'}
// Fotnotshänvisningar räknas inte, precis som hos Pandoc.
const text=html=>html.replace(/<a [^>]*class="footnote-ref"[^>]*>[\s\S]*?<\/a>/g,'').replace(/<[^>]*>/g,'').replace(/&(?:#x([\da-f]+)|#(\d+)|(\w+));/gi,(m,hex,dec,name)=>
  hex?String.fromCodePoint(parseInt(hex,16)):dec?String.fromCodePoint(+dec):entities[name]??m)

const slug=s=>s.trim().toLowerCase().replace(/[^\p{L}\p{M}\p{Nd}\p{Pc}\- ]/gu,'').replaceAll(' ','-')

export function rubrikId(html){
  const count=new Map()
  return html.replace(/<h([1-6]) id="[^"]*"([^>]*)>([\s\S]*?)<\/h\1>/g,(_,level,attrs,inner)=>{
    const base=slug(text(inner)), n=count.get(base)??0
    count.set(base,n+1)
    return `<h${level} id="${n?base+'-'+n:base}"${attrs}>${inner}</h${level}>`
  })
}
