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
  'i-repot': 'Finns i repot',
  kvar: 'Återstår',
  okontrollerat: 'Ej färdigkontrollerat',
  länkad: 'Länkat',
  externt: 'Avsiktligt externt',
};
const repository = 'https://github.com/melintobias/ronnegymnasiet-infomedia';
const form = document.getElementById('filter');
const search = document.getElementById('sok');
const state = document.getElementById('lage');
const deviation = document.getElementById('avvikelse');
const tree = document.getElementById('trad');
const status = document.getElementById('status');
const records = new Map();
const openBranches = new Set();
let roots = [];

function create(tag, text = '', className = '') {
  const element = document.createElement(tag);
  element.textContent = text;
  element.className = className;
  return element;
}

function normalize(text) {
  return text.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '');
}

function recordText(item) {
  return [
    item.titel, item.typ, item.reprofil, item.anteckning,
    item.avvikelse?.bedömning, item.avvikelse?.tidpunkt,
    ...(item.källor ?? []).flatMap((link) => [link.titel, link.fil, link.url]),
  ].filter(Boolean).join(' ');
}

function select(item, query, inheritedText = '') {
  const target = records.get(item.hänvisning);
  const ownText = recordText(item);
  const branchText = inheritedText + ' ' + ownText;
  const haystack = normalize(branchText + (target ? ' ' + recordText(target) : ''));
  const matchesWords = query.words.every((word) => haystack.includes(word));
  const matchesState = !query.state || item.läge === query.state;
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

function count(branch) {
  const counts = {};
  function visit({item, children, matches}) {
    if (item.läge && matches) counts[item.läge] = (counts[item.läge] ?? 0) + 1;
    children.forEach(visit);
  }
  visit(branch);
  return counts;
}

function countText(counts) {
  return Object.entries(labels)
    .filter(([state]) => counts[state])
    .map(([state, label]) => counts[state] + ' ' + label.toLowerCase())
    .join(' · ');
}

function projectLink(file) {
  const isDirectory = file.endsWith('/');
  const encoded = file.split('/').map(encodeURIComponent).join('/');
  return repository + (isDirectory ? '/tree/main/' : '/blob/main/') + encoded;
}

function addLinks(node, item) {
  const links = [...(item.källor ?? [])];
  if (item.reprofil) links.unshift({titel: 'Öppna i repot', fil: item.reprofil});
  if (item.hänvisning) links.unshift({titel: 'Visa posten i spåraren', id: item.hänvisning});
  if (!links.length) return;
  const group = create('div', '', 'links');
  for (const link of links) {
    const anchor = create('a', link.titel);
    if (link.id) {
      anchor.href = '#' + encodeURIComponent(link.id);
      anchor.dataset.record = link.id;
    } else {
      const url = new URL(link.fil ? projectLink(link.fil) : link.url);
      if (url.protocol !== 'https:') continue;
      anchor.href = url.href;
    }
    group.append(anchor);
  }
  node.append(group);
}

function display(branch, expand, isRoot = false) {
  const {item, children} = branch;
  const hasChildren = children.length > 0;
  const node = create(hasChildren ? 'details' : 'article', '', isRoot ? 'course' : 'record');
  const headline = create(hasChildren ? 'summary' : 'div');
  node.id = item.id;
  headline.append(create('span', item.titel, 'summary-title'));
  if (item.avvikelse) {
    const severity = item.avvikelse.bedömning;
    headline.append(create('span', severity === 'Övrig' ? 'Belagd avvikelse' : severity,
      severity === 'Allvarlig' ? 'flag serious' : 'flag'));
  }
  node.append(headline);

  const metadata = [item.typ, labels[item.läge], item.avvikelse?.tidpunkt].filter(Boolean).join(' · ');
  const summary = hasChildren ? countText(count(branch)) : '';
  if (metadata) node.append(create('p', metadata, 'meta'));
  if (summary) {
    if (isRoot) headline.append(create('span', summary, 'meta course-count'));
    else node.append(create('p', summary, 'meta'));
  }
  if (item.anteckning) node.append(create('p', item.anteckning, 'notes'));
  addLinks(node, item);

  if (hasChildren) {
    node.open = expand || openBranches.has(item.id);
    node.addEventListener('toggle', () => {
      if (expand) return;
      if (node.open) openBranches.add(item.id);
      else openBranches.delete(item.id);
    });
    const group = create('div', '', 'children');
    group.append(...children.map((child) => display(child, expand)));
    node.append(group);
  }
  return node;
}

function render() {
  const value = search.value.trim();
  const query = {
    words: value ? normalize(value).split(/\s+/) : [],
    state: state.value,
    deviation: deviation.value,
  };
  const expand = Boolean(value || query.state || query.deviation);
  const visible = roots.map((root) => select(root, query)).filter(Boolean);
  tree.replaceChildren(...visible.map((branch) => display(branch, expand, true)));
  const shown = visible.reduce((total, branch) =>
    total + Object.values(count(branch)).reduce((sum, n) => sum + n, 0), 0);
  status.textContent = visible.length
    ? shown + (shown === 1 ? ' materialpost' : ' materialposter')
    : 'Inga träffar.';
}

function reveal(id) {
  const node = document.getElementById(id);
  if (!node) return;
  for (let ancestor = node; ancestor && ancestor !== tree; ancestor = ancestor.parentElement) {
    if (ancestor.tagName === 'DETAILS') {
      openBranches.add(ancestor.id);
      ancestor.open = true;
    }
  }
  node.scrollIntoView({block: 'nearest'});
  const focus = node.querySelector(':scope > summary') ?? node;
  focus.tabIndex = 0;
  focus.focus({preventScroll: true});
}

form.addEventListener('submit', (event) => event.preventDefault());
form.addEventListener('input', render);
tree.addEventListener('click', (event) => {
  const link = event.target.closest('a[data-record]');
  if (!link || event.button || event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
  event.preventDefault();
  const id = link.dataset.record;
  if (!document.getElementById(id)) {
    form.reset();
    render();
  }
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
  render();
  form.hidden = false;
  if (location.hash) reveal(decodeURIComponent(location.hash.slice(1)));
}

loadRegister().catch((error) => {
  console.error(error);
  status.textContent = 'Registret kunde inte läsas. Försök att ladda om sidan.';
});
