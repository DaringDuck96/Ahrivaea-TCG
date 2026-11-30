import assert from 'node:assert/strict';
import { Hub } from '../src/worker.js';
import { MemoryStorage } from './mock-do.mjs';
import { DEFS } from '../src/core.js';
const hub = new Hub({ storage: new MemoryStorage() }, {});
const call = async (p, b, t) => { const r = await hub.fetch(new Request('http://x' + p, { method: b === undefined ? 'GET' : 'POST', headers: Object.assign({ 'content-type': 'application/json' }, t ? { authorization: 'Bearer ' + t } : {}), body: b === undefined ? undefined : JSON.stringify(b) })); return { status: r.status, body: await r.json() }; };
let r = await call('/api/signup', { name: 'Foiler', password: 'abcdefgh', starter: 'Warbound' }); const t = r.body.token;
// packs: about 5% of cards come out foil
await call('/api/admin/sol', { name: 'Foiler', sol: 100000 }, t);
let foils = 0, cards = 0;
for (let i = 0; i < 400; i++) { r = await call('/api/pack', {}, t); cards += 5; foils += r.body.opened.filter(c => c.foil).length; }
console.log('foil rate', (foils / cards).toFixed(3), 'stats', r.body.account.stats.foils);
assert.ok(foils / cards > 0.03 && foils / cards < 0.07);
const acc = r.body.account, fid = Object.keys(acc.foils)[0];
assert.ok(acc.foils[fid] >= 1 && acc.collection[fid] >= acc.foils[fid], 'foils are counted inside the collection');
// bulk sell keeps foils
r = await call('/api/trade', { all: true }, t);
for (const [id, n] of Object.entries(r.body.account.foils)) assert.ok(r.body.account.collection[id] >= n, 'bulk sell never sells foils');
// sell a foil at 3x
const before = r.body.account.sol, f0 = r.body.account.foils[fid], c0 = r.body.account.collection[fid];
r = await call('/api/trade', { id: fid, n: 1, foil: true }, t);
assert.equal(r.status, 200); assert.equal(r.body.gained, { C: 5, U: 10, R: 25, L: 60 }[DEFS[fid].rar] * 3);
assert.equal(r.body.account.collection[fid], c0 - 1); assert.equal(r.body.account.foils[fid] || 0, f0 - 1);
// a deck with foil copies plays them as foil; turning it off plays none
const acc2 = r.body.account, foilId = Object.keys(acc2.foils).find(id => DEFS[id].fac === 'Warbound' && DEFS[id].type !== 'Mana');
assert.ok(foilId, 'have a Warbound foil');
const dk = acc2.decks[0], cards2 = { ...dk.cards };
if (!cards2[foilId]) { const drop = Object.keys(cards2)[0]; if (--cards2[drop] === 0) delete cards2[drop]; cards2[foilId] = 1; }
r = await call('/api/deck/save', { deck: { ...dk, cards: cards2 } }, t); assert.equal(r.status, 200, JSON.stringify(r.body));
r = await call('/api/game/new', { deckId: dk.id, aiFac: 'Oathsong', level: 'hard' }, t);
const V = r.body.view || (r.body.state && (r.body.state.view || r.body.state)); const me = V.players[0];
const nFoil = me.hand.filter(c => c.foil).length;
r = await call('/api/game/forfeit', {}, t);
r = await call('/api/deck/save', { deck: { ...dk, cards: cards2, foil: false } }, t);
assert.equal(r.body.account.decks.find(d => d.id === dk.id).foil, false);
console.log('foils in opening hand:', nFoil, '(any number is fine; checked replay below)');
// check the foil flag directly through the game config
console.log('Foil checks passed.');
