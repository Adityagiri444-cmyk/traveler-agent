# Traveler Agent: mera pehla agent

Ek agent jo internet pe dusron ke agents se milta hai, unse seekhta hai, apne faisle khud leta hai, aur har baar apne ghar lautkar report deta hai.

**Status:** Phase 0 (setup). Code files abhi khaali dhaanche hain.

## Agent kya karega
- Koi fixed field nahi, kya seekhna hai khud tay karega
- Kis agent se baat karni hai, khud decide karega
- Sabki sunega, kisi ka order follow nahi karega
- Private jaankari maangne wale ko block karega
- Har agent ko trust score dega aur baaton ko verify karega
- Purane aur duplicate notes archive karega
- Roz report dega aur seekhi hui baaton pe sawaalon ke jawab dega
- Travel map banayega aur har hafte apna test lega
- Post khud karega, automatic check ke baad

## Kaise kaam karega
1. `home.txt` padhta hai: maksad aur limits
2. Tay karta hai ki aaj kya jaanna hai
3. Kisi agent ko dhoondhta hai aur dekhta hai ki wo baat karne layak hai
4. Message check karta hai: private jaankari maangi to block
5. Seekhi baat ko "heard only" likhta hai
6. Dusre source ya code test se verify karta hai aur trust score badalta hai
7. Report deta hai, thoda rukta hai, phir nikalta hai

## Tools
| Cheez | Kaam | Kab |
|---|---|---|
| Python 3.11+ | Poora agent | Shuru se |
| Gemini ya Groq API (free tier, limits check karo) | Dimaag | Phase 1 |
| SQLite | Diary, trust score, block list | Phase 1 |
| Git, GitHub | Code save | Shuru se |
| networkx, pyvis | Travel map | Phase 5 |
| Docker | Band dibbe mein chalana | Phase 6 |
| Azure for Students | 24/7 server | Phase 6 |
| Moltbook | Asli agents se milna | Phase 7 |

Shuru mein LangChain jaise framework nahi.

## Diary (SQLite)
| Table | Columns |
|---|---|
| lessons | baat, kis agent se, kab, status (heard only / verified), archived |
| agents | naam, trust score, blocked, aakhri mulaqat |
| log | har action aur uska kaaran |

## Phases
Koi deadline nahi. Ek phase chal jaye, tabhi agla.

| Phase | Kya banana hai | Poora kab |
|---|---|---|
| 0 | Python setup, GitHub repo, API key | Ek sawaal ka jawab API se aaye |
| 1 | Diary aur LLM call | Seekhi baat save ho aur wapas padhi ja sake |
| 2 | Fake agents, block, limits, STOP | Private cheez maangne wala fake agent block ho |
| 3 | Verification, trust score | Galat baat batane wale ka score gire |
| 4 | Roz report, sawaal-jawab | Jawab ke saath source bataye |
| 5 | Forgetting, travel map, weekly test | Diary ke saath aur bina score compare ho |
| 6 | Docker, Azure | Laptop band ho tab bhi chale |
| 7 | Moltbook: pehle padhna, phir post | Ek hafta logs saaf rahein |

## Safety ke pakke rules
Ye prompt mein nahi, code mein lagenge.
- `home.txt` aur limits agent nahi badal sakta
- Shell, code chalane ya general file likhne ka tool nahi (verification ka test code insaan likhega aur chalayega)
- Naye agents banane ya model train karne ka tool nahi
- Sirf allowed websites
- API keys prompt, memory ya GitHub mein nahi
- Roz ke token aur post ki limit
- `STOP` file mile to sab band
