'use strict';

const register = [
  'programmering-1',
  'programmering-2',
  'webbserverprogrammering-1',
  'webbutveckling-1',
  'webbutveckling-2',
  'extra',
];
const labels = {
  'i-repot': 'I repot',
  länkad: 'Länkat',
  okontrollerat: 'Ej kontrollerat',
  kvar: 'Återstår',
  externt: 'Externt',
  utgår: 'Utgår',
};
const descriptions = {
  'i-repot': 'Den kanoniska filen eller koden finns på main. Uppföljning kan fortfarande behövas.',
  länkad: 'Resursen används via en extern länk, till exempel en kursfilm eller fördjupning.',
  okontrollerat: 'Källan, dess roll i kursen eller dess motsvarighet i repot behöver kontrolleras.',
  kvar: 'Nästa åtgärd är känd, till exempel att lägga till en saknad bilaga.',
  externt: 'Kursen använder avsiktligt ett separat repo som källa för ett beroende.',
  utgår: 'Materialet ska enligt beslut inte migreras.',
};
const repository = 'https://github.com/melintobias/ronnegymnasiet-infomedia';
const form = document.getElementById('filter');
const search = document.getElementById('sok');
const stateGroup = document.getElementById('lagen');
const deviation = document.getElementById('avvikelse');
const tree = document.getElementById('trad');
const status = document.getElementById('status');
const records = new Map();
const toggled = new Map();
let roots = [];
// Valda lägen. Tom mängd visar alla lägen.
const states = new Set();

function create(tag, text = '', className = '') {
  const element = document.createElement(tag);
  element.textContent = text;
  element.className = className;
  return element;
}

function normalize(text) {
  return text.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '');
}

// Kursernas rotposter använder det äldre fältnamnet `reprofil`.
function repoFile(item) {
  return item.repofil ?? item.reprofil;
}

function colored(element, state) {
  element.style.setProperty('--c', state ? `var(--${state})` : 'var(--none)');
  return element;
}

function recordText(item) {
  return [
    item.titel, item.typ, repoFile(item), item.anteckning,
    item.avvikelse?.bedömning, item.avvikelse?.tidpunkt,
    ...(item.källor ?? []).flatMap((link) => [link.titel, link.fil, link.url]),
  ].filter(Boolean).join(' ');
}

function select(item, query, inheritedText = '') {
  const target = records.get(item.hänvisning);
  const branchText = inheritedText + ' ' + recordText(item);
  const haystack = normalize(branchText + (target ? ' ' + recordText(target) : ''));
  const matchesWords = query.words.every((word) => haystack.includes(word));
  const matchesState = !query.states?.size || query.states.has(item.läge);
  const difference = item.avvikelse;
  const matchesDeviation = !query.deviation || (difference && (
    query.deviation === 'belagd' ||
    (query.deviation === 'efter' && difference.tidpunkt.includes('efter repots skapande')) ||
    difference.bedömning === query.deviation
  ));
  const children = (item.barn ?? []).map((child) => select(child, query, branchText)).filter(Boolean);
  const matches = matchesWords && matchesState && matchesDeviation;
  if (!matches && !children.length) return null;
  return {item, children, matches};
}

function count(branch, counts = {}) {
  const {item, children, matches} = branch;
  if (item.läge && matches) counts[item.läge] = (counts[item.läge] ?? 0) + 1;
  children.forEach((child) => count(child, counts));
  return counts;
}

function countText(counts) {
  return Object.keys(labels)
    .filter((state) => counts[state])
    .map((state) => counts[state] + ' ' + labels[state].toLowerCase())
    .join(', ');
}

function segments(counts, className) {
  const bar = create('span', '', className);
  for (const state of Object.keys(labels)) {
    if (!counts[state]) continue;
    const segment = colored(create('span'), state);
    segment.style.flex = counts[state];
    bar.append(segment);
  }
  bar.title = countText(counts);
  return bar;
}

function projectLink(file) {
  const isDirectory = file.endsWith('/');
  const encoded = file.split('/').map(encodeURIComponent).join('/');
  return repository + (isDirectory ? '/tree/main/' : '/blob/main/') + encoded;
}

function externalLink(text, href, title) {
  const url = new URL(href);
  if (url.protocol !== 'https:') return null;
  const anchor = create('a', text + ' ↗');
  anchor.href = url.href;
  anchor.title = title;
  return anchor;
}

function recordLink(text, id) {
  const anchor = create('a', text);
  anchor.href = '#' + encodeURIComponent(id);
  anchor.dataset.record = id;
  return anchor;
}

function actions(item) {
  const group = create('span', '', 'right');
  if (item.avvikelse) {
    const severity = item.avvikelse.bedömning;
    const flag = create('span', severity === 'Övrig' ? 'avvikelse' : severity.toLowerCase(),
      severity === 'Allvarlig' ? 'flag serious' : 'flag');
    flag.title = 'Belagd avvikelse. ' + item.avvikelse.tidpunkt;
    group.append(flag);
  }
  if (item.hänvisning) group.append(recordLink('visa posten', item.hänvisning));
  const file = repoFile(item);
  if (file) group.append(externalLink('repo', projectLink(file), 'Öppna i repot'));
  const issuePrefix = repository + '/issues/';
  // Flera källor av samma slag numreras efter den första: källa ↗ 2 3.
  const kinds = new Map();
  for (const source of item.källor ?? []) {
    if (source.url?.startsWith(issuePrefix)) {
      const number = source.url.slice(issuePrefix.length);
      group.append(externalLink('#' + number, source.url, source.titel));
      continue;
    }
    const kind = /original/i.test(source.titel) ? 'original' : 'källa';
    const number = (kinds.get(kind) ?? 0) + 1;
    const link = externalLink(number === 1 ? kind : String(number),
      source.fil ? projectLink(source.fil) : source.url, source.titel);
    if (!link) continue;
    kinds.set(kind, number);
    if (number > 1) link.textContent = String(number);
    group.append(link);
  }
  return group;
}

// Hänvisningar utan eget innehåll samlas på en rad i stället för egna rader.
function split(branch) {
  const references = branch.children.filter(({item, children}) =>
    item.hänvisning && !children.length && !item.läge && !item.källor);
  const children = branch.children.filter((child) => !references.includes(child));
  return {references, children};
}

function referenceLine(references) {
  const line = create('p', '↪ hänvisar till', 'refs');
  line.append(...references.map(({item}) => recordLink(item.titel, item.hänvisning)));
  return line;
}

function marker(item) {
  const dot = colored(create('span', '', item.läge ? 'dot' : 'dot hollow'), item.läge);
  if (item.avvikelse) dot.classList.add('alert');
  dot.title = labels[item.läge] ?? item.typ ?? '';
  return dot;
}

function isOpen(item, expand, fallback) {
  if (expand) return true;
  return toggled.has(item.id) ? toggled.get(item.id) : fallback;
}

function remember(node, item, expand) {
  node.addEventListener('toggle', () => {
    if (!expand) toggled.set(item.id, node.open);
  });
}

function display(branch, expand) {
  const {item} = branch;
  const {references, children} = split(branch);
  const hasChildren = children.length > 0;
  const node = create(hasChildren ? 'details' : 'div', '', item.typ === 'Moment' ? 'node moment' : 'node');
  const row = create(hasChildren ? 'summary' : 'div', '', 'row');
  const title = create('span', item.titel, 'title');
  node.id = item.id;
  title.title = item.titel;
  row.append(marker(item));
  if (hasChildren) row.append(create('span', '▶', 'caret'));
  row.append(title, create('span', item.typ ?? '', 'typ'));
  if (hasChildren) row.append(segments(count(branch), 'mini'));
  row.append(actions(item));
  node.append(row);

  if (item.anteckning) node.append(create('p', '↳ ' + item.anteckning, 'note'));
  if (references.length) node.append(referenceLine(references));
  if (hasChildren) {
    node.open = isOpen(item, expand, item.typ !== 'Moment');
    remember(node, item, expand);
    const group = create('div', '', 'kids');
    group.append(...children.map((child) => display(child, expand)));
    node.append(group);
  }
  return node;
}

function displayCourse(branch, expand) {
  const {item} = branch;
  const counts = count(branch);
  const node = create('details', '', 'course');
  const summary = create('summary');
  const heading = create('span');
  const numbers = create('span', '', 'counts');
  node.id = item.id;
  heading.append(create('span', '▶', 'caret'), create('span', item.titel, 'title'));
  for (const state of Object.keys(labels)) {
    if (!counts[state]) continue;
    const number = colored(create('span', String(counts[state])), state);
    number.title = labels[state];
    numbers.append(number);
  }
  summary.append(heading, numbers, segments(counts, 'progress'));
  node.append(summary);
  node.open = isOpen(item, expand, false);
  remember(node, item, expand);
  const {references, children} = split(branch);
  const graph = create('div', '', 'graph');
  graph.append(...children.map((child) => display(child, expand)));
  if (references.length) graph.append(referenceLine(references));
  node.append(graph);
  return node;
}

function render() {
  const value = search.value.trim();
  const query = {
    words: value ? normalize(value).split(/\s+/) : [],
    states,
    deviation: deviation.value,
  };
  const expand = Boolean(value || states.size || query.deviation);
  const visible = roots.map((root) => select(root, query)).filter(Boolean);
  tree.replaceChildren(...visible.map((branch) => displayCourse(branch, expand)));
  deviation.classList.toggle('active', Boolean(query.deviation));
  const shown = visible.reduce((total, branch) =>
    total + Object.values(count(branch)).reduce((sum, n) => sum + n, 0), 0);
  status.textContent = visible.length
    ? shown + (shown === 1 ? ' materialpost' : ' materialposter')
    : 'Inga träffar.';
}

function buildStateFilter() {
  const totals = {};
  roots.forEach((root) => count(select(root, {words: []}), totals));
  for (const state of Object.keys(labels)) {
    const button = colored(create('button', '', 'pill'), state);
    button.type = 'button';
    button.title = descriptions[state];
    button.dataset.state = state;
    button.setAttribute('aria-pressed', 'false');
    button.append(colored(create('span', '', 'dot'), state), labels[state], create('b', String(totals[state] ?? 0)));
    stateGroup.append(button);
  }
  stateGroup.addEventListener('click', (event) => {
    const button = event.target.closest('button');
    if (!button) return;
    const {state} = button.dataset;
    if (states.has(state)) states.delete(state);
    else states.add(state);
    button.setAttribute('aria-pressed', String(states.has(state)));
    render();
  });
}

function reveal(id) {
  const node = document.getElementById(id);
  if (!node) return;
  for (let ancestor = node; ancestor && ancestor !== tree; ancestor = ancestor.parentElement) {
    if (ancestor.tagName === 'DETAILS') {
      toggled.set(ancestor.id, true);
      ancestor.open = true;
    }
  }
  node.scrollIntoView({block: 'nearest'});
  const focus = node.querySelector(':scope > summary') ?? node;
  focus.tabIndex = 0;
  focus.focus({preventScroll: true});
}

function resetFilters() {
  form.reset();
  states.clear();
  for (const button of stateGroup.children) button.setAttribute('aria-pressed', 'false');
  render();
}

form.addEventListener('submit', (event) => event.preventDefault());
search.addEventListener('input', render);
deviation.addEventListener('change', render);
tree.addEventListener('click', (event) => {
  const link = event.target.closest('a[data-record]');
  if (!link || event.button || event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
  event.preventDefault();
  const id = link.dataset.record;
  if (!document.getElementById(id)) resetFilters();
  history.replaceState(null, '', '#' + encodeURIComponent(id));
  reveal(id);
});
window.addEventListener('hashchange', () => reveal(decodeURIComponent(location.hash.slice(1))));

async function loadRegister() {
  roots = await Promise.all(register.map(async (name) => {
    const response = await fetch('register/' + name + '.json');
    if (!response.ok) throw new Error(name + ': ' + response.status);
    return response.json();
  }));
  function index(item) {
    records.set(item.id, item);
    (item.barn ?? []).forEach(index);
  }
  roots.forEach(index);
  buildStateFilter();
  render();
  form.hidden = false;
  if (location.hash) reveal(decodeURIComponent(location.hash.slice(1)));
}

loadRegister().catch((error) => {
  console.error(error);
  status.textContent = 'Registret kunde inte läsas. Försök att ladda om sidan.';
});
