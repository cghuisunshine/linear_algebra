#!/usr/bin/env node
'use strict';
// Exercise the generated reader script without a browser or dependencies.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const page = fs.readFileSync(process.argv[2] || path.join(__dirname, '../lecture-25-book.html'), 'utf8');
const script = [...page.matchAll(/<script>([\s\S]*?)<\/script>/g)].at(-1)[1];
const css = page.match(/<style>([\s\S]*?)<\/style>/)[1];
const mobileCSS = css.match(/@media\(max-width:(\d+)px\)\{\.sidebar\{[^}]*visibility:hidden/);
assert.ok(mobileCSS, 'Find the CSS breakpoint that hides the sidebar');
const breakpoint = Number(mobileCSS[1]);

function element(textContent = '') {
  const events = {}, attrs = {}, classes = new Set();
  return {
    textContent, childNodes: [], hidden: false, open: false, events, attrs,
    classList: {
      contains: name => classes.has(name),
      remove: name => classes.delete(name),
      toggle(name, force = !classes.has(name)) {
        if (force) classes.add(name); else classes.delete(name);
        return force;
      }
    },
    addEventListener: (name, fn) => { events[name] = fn; },
    setAttribute: (name, value) => { attrs[name] = value; },
    removeAttribute: name => { delete attrs[name]; },
    getAttribute: name => attrs[name],
    focus() { this.focused = true; }
  };
}

function reader(width, collapsed = false) {
  const ids = Object.fromEntries([
    'contents', 'book-nav', 'nav-toggle', 'overlay', 'transcript-toggle',
    'print-button', 'book-search', 'search-status', 'source-notes', 'find-tools',
    'find-prev', 'find-next', 'find-clear', 'find-all', 'find-edit'
  ].map(id => [id, element()]));
  const body = element(), source = element(), documentEvents = {};
  const studies = ['orthogonal eigenprojectors', 'positive pivots'];
  const captions = ['a conjugate pair', 'the original lecture'];
  const chapters = studies.map((study, i) => {
    const section = element(`${study} ${captions[i]}`);
    section.id = `section-${i}`;
    section.querySelector = () => element(study);
    return section;
  });
  const links = chapters.map(ch => {
    const link = element(); link.setAttribute('href', `#${ch.id}`); return link;
  });
  const transcripts = chapters.map(() => element());
  chapters.forEach((section,i) => {
    const details = transcripts[i];
    details.parentElement = {closest: () => null};
    section.childNodes = [studies[i]+' ', ...captions[i].split(/(?<= )/)].map((data,j) => ({
      nodeType: 3, data, length: data.length, parentElement: {closest: () => j ? details : null}
    }));
  });
  const saved = new Map([['strang-book-nav-collapsed', JSON.stringify(collapsed)]]);
  const media = {addEventListener() {}};
  ids['book-nav'].querySelectorAll = () => links;
  ids.contents.querySelector = () => source;
  const context = {
    document: {
      body, getElementById: id => ids[id],
      querySelectorAll: selector => selector === '.chapter' ? chapters : transcripts,
      querySelector: () => element(),
      createRange: () => ({
        setStart(node){this.startContainer=node;}, setEnd(){}, getBoundingClientRect:()=>({top:100})
      }),
      addEventListener: (name, fn) => { documentEvents[name] = fn; }
    },
    matchMedia(query) {
      assert.equal(query, `(max-width:${breakpoint}px)`, 'JS and CSS mobile breakpoints agree');
      media.matches = width <= breakpoint; return media;
    },
    localStorage: {getItem: key => saved.get(key), setItem: (key, value) => saved.set(key, value)},
    URLSearchParams, history: {replaceState(_,__,hash){context.location.hash=hash.slice(1);}},
    location: {}, window: {print() {}, scrollBy(){}, getSelection:()=>({selectAllChildren(){}})},
    IntersectionObserver: class { observe() {} }
  };
  vm.runInNewContext(script, context);
  const click = id => ids[id].events.click();
  const search = query => { ids['book-search'].value = query; ids['book-search'].events.input(); };
  return {ids, body, transcripts, links, click, search, documentEvents, context, saved};
}

for (const width of [375, 733, 734, 760, 780, 781, 1200]) {
  for (const collapsed of [false, true]) {
    const r = reader(width, collapsed), mobile = width <= breakpoint;
    assert.equal(r.ids.contents.inert, mobile || collapsed);
    r.click('nav-toggle');
    assert.equal(r.ids.contents.inert, mobile ? false : !collapsed);
    assert.equal(r.ids['nav-toggle'].attrs['aria-expanded'], String(!r.ids.contents.inert));
    if (mobile) {
      assert.ok(r.body.classList.contains('nav-open'));
      r.documentEvents.keydown({key: 'Escape'});
      assert.equal(r.ids.contents.inert, true);
      assert.ok(r.ids['nav-toggle'].focused);
      r.click('nav-toggle'); r.click('overlay');
      assert.equal(r.ids.contents.inert, true);
    } else {
      assert.equal(r.saved.get('strang-book-nav-collapsed'), JSON.stringify(!collapsed));
    }
  }
}
const r = reader(760);
r.transcripts[1].open = true;
r.search('conjugate pair');
assert.ok(r.transcripts[0].open, 'A caption-only match opens its transcript');
assert.equal(r.links[0].hidden, false);
assert.equal(r.links[1].hidden, true);
assert.equal(r.ids['search-status'].hidden, false);
r.ids['book-search'].events.keydown({key: 'Enter'});
assert.equal(r.context.location.hash, 'section-0');
assert.equal(r.ids['search-status'].textContent, '1 of 1');
r.search('A');
r.click('find-next');
assert.equal(r.ids['search-status'].textContent, '1 of 5');
r.click('find-prev');
assert.equal(r.ids['search-status'].textContent, '5 of 5');
r.search('no matching phrase');
assert.equal(r.ids['search-status'].textContent, 'No sections match this phrase.');
r.search('');
assert.equal(r.transcripts[0].open, false, 'Clearing search restores closed transcripts');
assert.equal(r.transcripts[1].open, true, 'Clearing search preserves previously open transcripts');
assert.ok(r.links.every(link => !link.hidden));
r.click('transcript-toggle');
assert.ok(r.transcripts.every(t => t.open));
r.click('transcript-toggle');
assert.ok(r.transcripts.every(t => !t.open));
console.log('PASS: reader navigation at mobile boundary widths, saved sidebar state, Escape and overlay, caption search, search restoration, and transcript controls.');
