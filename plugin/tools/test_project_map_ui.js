// DOM interaction smoke test, not a browser rendering/accessibility test.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
class Element {
  constructor(tag) { this.tag = tag; this.children = []; this.textContent = ''; this.attributes = {}; this.style = {}; this.scrollTop = 0; this.clientHeight = 500; this.clientWidth = 800; this.scrollWidth = 1200; }
  getBoundingClientRect() { return {height: 1800 * (parseFloat(this.style.width || '100') / 100)}; }
  focus(options) { this.focusOptions = options; }
  scrollIntoView() { window.scrollY = 8000; window.scrolledTarget = this.id; window.scrolledElement = this; }
  append(...children) { this.children.push(...children); for(const child of children)child.parentNode=this; }
  replaceChildren(...children) { this.children = children; }
  setAttribute(key, value) { this.attributes[key] = value; }
}
const ids = {};
const document = {
  body: new Element('body'),
  getElementById(id) { return ids[id] ||= new Element('div'); },
  createElement(tag) { return new Element(tag); },
  createElementNS(ns, tag) { return new Element(tag); }
};
ids.search = new Element('input'); ids.search.value = '';
const html = fs.readFileSync(process.argv[2], 'utf8');
assert(html.indexOf('id="structural-section"')>html.indexOf('id="reading-companions"'),
  'Structural relationships must follow code and reading suggestions');
const script = html.split('<script>')[1].split('</script>')[0];
const window = {scrollX: 12, scrollY: 480, location: {hash: '', pathname: '/' + require('node:path').basename(process.argv[2]), search: ''},
  history: {replaceState(state, title, url) { window.restoredURL = url; }},
  scrollTo(x, y) { this.scrollX = x; this.scrollY = y; }};
const context = vm.createContext({document, window});
vm.runInContext(script, context);
if(!/"source_revision":/.test(html))
  assert(/^.+ · working · [0-9a-f]{8} · Карта проєкту$/.test(document.title), 'Title without Git must name project, working and snapshot: '+document.title);
// Independent reloads share browser storage, not a JS context or DOM nodes.
const stored = new Map();
const storage = {getItem(key) { return stored.get(key) ?? null; }, setItem(key,value) { stored.set(key,value); }};
function reload(storageValue=storage, pathname='/saved-map/index.html') {
 const freshIds={search:Object.assign(new Element('input'),{value:''})};
 const freshDocument={...document,getElementById(id){return freshIds[id] ||= new Element('div');}};
 const freshWindow={...window,localStorage:storageValue,location:{hash:'',pathname,search:''}};
 const runtime=vm.createContext({document:freshDocument,window:freshWindow});
 vm.runInContext(script,runtime);
 return runtime;
}
const firstLoad=reload();
vm.runInContext(`
for(const key of ['section:scenarios','section:responsibilities','section:relationships','section:roadmap']){
 const node=disclosures.get(key);node.open=false;node.ontoggle();
}
const folderKey=[...disclosures.keys()].find(key=>key.startsWith('folder:'));
disclosures.get(folderKey).open=false;disclosures.get(folderKey).ontoggle();
const typesKey=[...disclosures.keys()].find(key=>key.startsWith('types:'));
disclosures.get(typesKey).open=true;disclosures.get(typesKey).ontoggle();
$('search').value='Player';tree();$('search').value='';tree();
if(disclosures.get(folderKey).open!==false||disclosures.get(typesKey).open!==true)throw Error('Search overwrote tree state');
`,firstLoad);
const secondLoad=reload(storage,'/saved-map/map.html');
vm.runInContext(`
for(const key of ['section:scenarios','section:responsibilities','section:relationships','section:roadmap'])
 if(disclosures.get(key).open!==false)throw Error('Disclosure state lost on reload: '+key);
const folderKey=[...disclosures.keys()].find(key=>key.startsWith('folder:'));
const typesKey=[...disclosures.keys()].find(key=>key.startsWith('types:'));
if(disclosures.get(folderKey).open!==false||disclosures.get(typesKey).open!==true)throw Error('Tree state lost on reload');
if($('semantic-sections').children.length!==3)throw Error('Expected three independent semantic panels');
for(const panel of $('semantic-sections').children){
 if(panel.tag!=='details'||panel.children[0].tag!=='summary')throw Error('Panel is not independently collapsible');
 if(panel.parentNode===$('semantic'))throw Error('Panel still nested in scenarios');
}
$('map-page').onclick();
`,secondLoad);
assert.equal(vm.runInContext("$('execution-map').hidden",reload()),false,'Map visibility persists');
assert.equal(vm.runInContext("disclosures.get('section:responsibilities').open",reload(storage,'/other-map/index.html')),true,'Maps keep separate state');
reload({getItem(){throw Error('Storage blocked');},setItem(){throw Error('Storage blocked');}});
reload({getItem(){return '{bad json';},setItem(){}});
ids['return-position'].hidden=true;
const all = element => [element, ...element.children.flatMap(all)];
let clicks = 0;
for (const root of Object.values(ids)) {
  for (const link of all(root).filter(e => e.tag === 'a' && e.onclick)) {
    let prevented = false;
    link.onclick({preventDefault() { prevented = true; }});
    const target = Number((link.href || link.attributes.href).slice(2));
    assert(ids.source.children.some(e => e.id === 'L' + target), 'Missing source target');
    assert(ids.filename.textContent, 'Missing file heading');
    assert(prevented, 'Source navigation must handle browser default explicitly');
    assert.equal(window.scrolledTarget, 'L' + target, 'Every click must scroll, including repeated line numbers');
    const wholeFile = link.textContent === ids.filename.textContent.split('/').pop();
    assert.equal(ids.source.children.find(e => e.id === 'L' + target).className, wholeFile ? 'line' : 'line selected',
      'Navigation highlights the exact destination line');
    assert.equal(window.scrollY, 8000);
    window.scrollY = 9000;
    const readingOrigin=all(ids.semantic).includes(link)||all(ids['semantic-sections']).includes(link)||all(ids['execution-map']).includes(link);
    assert.equal(ids['return-position'].hidden, !readingOrigin);
    ids['return-position'].onclick();
    assert.equal(window.scrollX, 12);
    assert.equal(window.scrollY, readingOrigin?480:9000, 'Only explanation/map links save a reading position');
    assert.equal(ids['return-position'].hidden, true);
    if(readingOrigin)assert.equal(link.focusOptions.preventScroll, true);
    window.scrollY=480;
    clicks++;
  }
}
assert(clicks > 0, 'Fixture must exercise source navigation');
const readingLink=all(ids.semantic).find(e=>e.tag==='a'&&e.onclick);
const fileLink=all(ids.tree).find(e=>e.tag==='a'&&e.onclick);
if(readingLink&&fileLink){
 window.scrollY=640;readingLink.onclick({preventDefault(){}});
 window.scrollY=9200;fileLink.onclick({preventDefault(){}});
 ids['page-top'].onclick();assert.equal(window.scrollY,0,'Up always returns to page top');
 assert.equal(ids['return-position'].hidden,false,'Up preserves reading bookmark');
 ids['return-position'].onclick();assert.equal(window.scrollY,640,'File switching must not overwrite reading bookmark');
}
window.scrollY=480;

ids['map-page'].onclick();
assert.equal(ids['execution-map'].hidden,false);
assert.equal(ids['map-page'].attributes['aria-pressed'],'true');
assert.equal(ids['semantic-details'].open,false);
ids['explanations-page'].onclick();
assert.equal(ids['semantic-details'].open,true);
assert.equal(window.scrolledElement,ids['semantic-heading'],'Explanation button scrolls to its heading');
assert.equal(ids['execution-map'].hidden,false,'Explanation button keeps map visible');
ids['map-page'].onclick();
assert.equal(ids['execution-map'].hidden,true);
assert.equal(ids['map-page'].attributes['aria-pressed'],'false');
if(ids['flow-toolbar']?.children.length){
  const viewport=ids['flow-viewport'];viewport.scrollTop=200;
  ids['flow-toolbar'].children[0].onclick();
  assert.equal(viewport.scrollLeft,200,'Zoom centers horizontally');
  assert(Math.abs(viewport.scrollTop-110)<0.001,'Zoom preserves vertical reading center');
  ids['flow-toolbar'].children[1].onclick();
  assert(Math.abs(viewport.scrollTop-200)<0.001,'Zoom in restores vertical center');
}
vm.runInContext(`
const syntaxParent=document.createElement('div');
const syntaxSample='using System; public class Test { string value = "<tag>"; /* comment */ }';
paintCode(syntaxSample,syntaxParent,true,{blockComment:false,verbatim:false});
if(syntaxParent.children.map(e=>e.textContent).join('')!==syntaxSample)throw Error('Coloring changed source');
for(const kind of ['using','declaration','string','comment'])if(!syntaxParent.children.some(e=>e.className==='code-'+kind))throw Error('Missing syntax category '+kind);
`, context);
ids.search.value = 'no-such-type-xyz'; ids.search.oninput();
assert.equal(ids.tree.children.length, 0);
ids.search.value = ''; ids.search.oninput();
assert(ids.tree.children.length > 0);
vm.runInContext(`
const cards=$('graph').children;
for(const [file,topics]of Object.entries(reading.files||{})){
 show(file);
 const panel=$('reading-companions');
 if(panel.hidden)throw Error('Reading suggestions hidden for matched source');
 const links=panel.children.flatMap(el=>el.children).flatMap(el=>el.children).filter(el=>el.tag==='a');
 if(links.length!==topics.reduce((sum,t)=>sum+t.sections.length,0))throw Error('Missing note links');
 if(links.some(a=>!a.href.startsWith('notes/')||a.target!=='_blank'))throw Error('Bad offline reading link');
}
const unrelated=data.files.find(f=>!(reading.files||{})[f.path]);
if(unrelated){show(unrelated.path);if(!$('reading-companions').hidden)throw Error('Stale reading suggestions');}
const flattenText=el=>el.textContent+el.children.map(flattenText).join('');
const steps=$('semantic').children.filter(el=>el.className==='scenario-step');
if(steps.length!==(notes.scenarios||[]).length)throw Error('Scenario steps missing');
steps.forEach((step,i)=>{
 const body=step.children[1];
 const withoutLinks=el=>el.tag==='a'?'':el.textContent+el.children.map(withoutLinks).join('');
 if(withoutLinks(body)!==notes.scenarios[i].text)throw Error('Scenario prose changed');
 const expectedHeading=notes.scenarios[i].text.match(/^\d+\.\s+[^.]+\./);
 if(expectedHeading){const heading=body.children.find(el=>el.className==='scenario-title');if(!heading||withoutLinks(heading)!==expectedHeading[0])throw Error('Heading broken across evidence parts');}
});
const splitStep={text:'2. Занурення в new Game. Awake далі.',evidence:[{file:data.files[0].path,line:1}],parts:[{text:'2. Занурення в new Game',refs:[0]},{text:'. Awake далі.'}]};
const splitParent=document.createElement('p');renderExplanation(splitStep,splitParent,true);
const splitTitle=splitParent.children[0];
if(splitTitle.className!=='scenario-title'||!splitTitle.children.some(el=>el.tag==='a'))throw Error('Title must retain inline evidence');
const sample=document.createElement('p');
const termSample=data.nodes[0].name+' Awake onLoaded Якщо new <tag>';
paintExplanation(termSample,sample);
if(flattenText(sample)!==termSample)throw Error('Term colors changed prose');
for(const kind of ['type','method','member','condition','keyword'])if(!sample.children.some(el=>el.className==='term-'+kind))throw Error('Missing term color '+kind);
const expectedFiles=new Set([...data.nodes.map(n=>n.file),...data.edges.map(e=>e.file)]);
const withoutEvidence=el=>el.tag==='a'?'':el.textContent+el.children.map(withoutEvidence).join('');
for(const key of ['responsibilities','relationships','roadmap']){
 const panel=disclosures.get('section:'+key);
 const entries=panel.children.filter(el=>el.className==='explanation-card');
 if(entries.length!==(notes[key]||[]).length)throw Error('Missing shared cards: '+key);
 entries.forEach((entry,i)=>{
  if(entry.children[0].tag!=='h3')throw Error('Missing card title: '+key);
  const body=entry.children.find(el=>el.tag==='p');
  if(withoutEvidence(body)!==notes[key][i].text)throw Error('Shared formatting changed prose: '+key);
  if(!body.children.some(el=>el.className==='explanation-paragraph'))throw Error('Missing readable paragraphs');
 });
}
const paragraphSample=document.createElement('p');
const prose='Game starts. Awake runs. SceneLoader waits. Game returns. <script> stays text.';
renderExplanation({text:prose,evidence:[]},paragraphSample);
if(withoutEvidence(paragraphSample)!==prose)throw Error('Paragraph wrapping changed literal text');
if(paragraphSample.children.filter(el=>el.className==='explanation-paragraph').length<2)throw Error('Long text remains one paragraph');
for(const file of data.files){
 show(file.path);
 const expected=(notes.responsibilities||[]).filter(item=>item.evidence.some(e=>e.file===file.path));
 if($('explanation').children.length!==expected.length)throw Error('Selected-file responsibilities missing');
 $('explanation').children.forEach((entry,i)=>{
  if(entry.className!=='explanation-card')throw Error('Selected-file explanation bypasses shared style');
  if(withoutEvidence(entry.children.find(el=>el.tag==='p'))!==expected[i].text)throw Error('Selected-file prose changed');
 });
}
if(cards.length!==expectedFiles.size)throw Error('Expected one diagram per file');
for(const card of cards){
 const file=card.attributes['data-file'];
 const keys=new Set(data.nodes.filter(n=>n.file===file).map(n=>'type:'+n.id));
 for(const e of data.edges.filter(e=>e.file===file)){
  if(!e.targets.length)keys.add('unresolved:'+e.expression);
  for(const id of e.targets)keys.add('type:'+id);
 }
 const svg=card.children[1].children[0];
 const targets=svg.children.filter(el=>el.tag==='a');
 if(targets.length!==keys.size+1)throw Error('Duplicate or missing relationship target: '+file);
}
`,context);
// Self-check mode hides each step's explanation until the student opens it; course gates come from state.md.
// Maps saved before these features embed the older template; the Python tests require them in new output.
const modern=html.includes('self-check-toggle');
if(modern)vm.runInContext(`
if((notes.scenarios||[]).length){
 if(!selfCheckToggle||selfCheckToggle.attributes['aria-pressed']!=='false')throw Error('Self-check must start off');
 if(selfCheckSteps.length!==notes.scenarios.length)throw Error('Self-check step missing');
 if(selfCheckSteps.some(s=>s.body.hidden||!s.prompt.hidden))throw Error('Explanations hidden without self-check');
 selfCheckToggle.onclick();
 if(selfCheckToggle.attributes['aria-pressed']!=='true')throw Error('Self-check toggle state');
 if(selfCheckSteps.some(s=>!s.body.hidden||s.prompt.hidden))throw Error('Self-check did not hide explanations');
 selfCheckSteps[0].prompt.children.find(el=>el.tag==='button').onclick();
 if(selfCheckSteps[0].body.hidden||!selfCheckSteps[0].prompt.hidden)throw Error('Reveal failed');
 if(selfCheckSteps.length>1&&!selfCheckSteps[1].body.hidden)throw Error('Reveal opened other steps');
 selfCheckToggle.onclick();
 if(selfCheckSteps.some(s=>s.body.hidden||!s.prompt.hidden))throw Error('Self-check off must show all');
}
if(course.lesson){
 const card=disclosures.get('section:roadmap').children.find(el=>el.className==='course-card');
 if(!card)throw Error('Course card missing');
 const list=card.children.find(el=>el.tag==='ul');
 if(list.children.length!==(course.gates||[]).length)throw Error('Gate missing from course card');
}
`,context);
const selfStore=new Map();
const selfStorage={getItem(key){return selfStore.get(key)??null;},setItem(key,value){selfStore.set(key,value);}};
if(modern){vm.runInContext('if(selfCheckToggle)selfCheckToggle.onclick();',reload(selfStorage));
vm.runInContext(`if(selfCheckToggle&&(selfCheckToggle.attributes['aria-pressed']!=='true'||selfCheckSteps.some(s=>!s.body.hidden)))
 throw Error('Self-check state lost on reload');`,reload(selfStorage,'/saved-map/map.html'));}
console.log(`DOM smoke PASS: ${clicks} source links; search and graph handlers executed`);
