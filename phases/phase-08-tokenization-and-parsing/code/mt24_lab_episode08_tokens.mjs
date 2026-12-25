// Episode 8: how real tokenizers cut the words on screen.   npm i gpt-tokenizer@4.1.2 && node mt24_lab_episode08_tokens.mjs
// r50k_base = GPT-2 and GPT-3, cl100k_base = GPT-4, o200k_base = GPT-4o
import * as r50k from 'gpt-tokenizer/encoding/r50k_base'
import * as cl100k from 'gpt-tokenizer/encoding/cl100k_base'
import * as o200k from 'gpt-tokenizer/encoding/o200k_base'
import fs from 'fs'

const cut = (m, s) => { const ids = m.encode(s); return { ids, pieces: ids.map(i => m.decode([i])) } }
const words = ['unbelievable', 'lowest', 'Lowest', ' lowest', 'LOWEST', "How many r's are in strawberry?"]
const lines = {
  greeting_en: 'Peace be upon you', greeting_ar: 'السلام عليكم',
  udhr1_en: 'All human beings are born free and equal in dignity and rights.',
  udhr1_ar: 'يولد جميع الناس أحرارًا متساوين في الكرامة والحقوق.',
}
const out = { gpt4o: {}, counts: {} }
for (const w of words) out.gpt4o[w] = cut(o200k, w)
for (const [k, s] of Object.entries(lines)) out.counts[k] = { 'GPT-2': r50k.encode(s).length, 'GPT-4': cl100k.encode(s).length, 'GPT-4o': o200k.encode(s).length }
fs.writeFileSync('mt24_lab_episode08_tokens.json', JSON.stringify(out, null, 1))
console.log(JSON.stringify(out, null, 1))
