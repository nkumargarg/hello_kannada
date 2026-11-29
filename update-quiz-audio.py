from pathlib import Path
import re,sys
p=Path(sys.argv[1] if len(sys.argv)>1 else 'index.html')
h=p.read_text(encoding='utf-8')
a=h.index('function show(){'); b=h.index('const words=',a)
s=h[a:b]
if 'function steps(' in h:
 assert 'mark(mode' in s, 'Unrecognized progress hook; no file changed.'
old=re.findall(r"<[^>]+>", '')
for old,new in [("<div>${t==='pic'?picture(r):t==='meaning'?kn(r):mm(r)}</div>", '<div class="question-prompt">${t===\'pic\'?picture(r):t===\'meaning\'?kn(r)+audioButton(r):mm(r)+\' \'+audioButton(r,true)}</div>'), ('`<button onclick="answer(${i})">${t===\'meaning\'?mm(o):kn(o)}</button>`', '`<div class="option-audio"><button class="answer-option" onclick="answer(${i})">${t===\'meaning\'?mm(o):kn(o)}</button>${audioButton(o,true)}</div>`'), ('<button id="replay">Hear correct answer</button>', ''), ("$('choices').querySelectorAll('button').forEach(b=>b.disabled=true);", "$('choices').querySelectorAll('.answer-option').forEach((b,j)=>{b.disabled=true;if(choices[j]===r)b.classList.add('answer-right');else if(j===i)b.classList.add('answer-wrong')});$('view').querySelectorAll('[data-after-answer]').forEach(b=>b.hidden=false);"), ("$('replay').onclick=()=>speak(R.indexOf(r));speak(R.indexOf(t==='meaning'?r:picked));", 'playResult(ok);')]:
 if old not in s: raise SystemExit("Expected quiz markup not found; no file changed.")
 s=s.replace(old,new,1)
h=h[:a]+'function audioButton(r,after=false){return `<button type="button" class="pronounce" ${after?\'hidden data-after-answer\':\'\'} onclick="speak(${R.indexOf(r)})" aria-label="Play Kannada pronunciation" title="Play Kannada pronunciation"><svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20"><path d="M3 9v6h4l5 4V5L7 9z" fill="currentColor"/><path d="M15 9q3 3 0 6m3-9q6 6 0 12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>`}\nlet feedbackAudio;function playResult(ok){try{window.speechSynthesis?.cancel();const Audio=window.AudioContext||window.webkitAudioContext;if(!Audio)return;const c=feedbackAudio??=new Audio();const play=()=>{const start=c.currentTime; (ok?[660,880]:[330,220]).forEach((hz,i)=>{const o=c.createOscillator(),g=c.createGain(),t=start+i*.105;o.frequency.value=hz;g.gain.setValueAtTime(.001,t);g.gain.exponentialRampToValueAtTime(.12,t+.014);g.gain.exponentialRampToValueAtTime(.001,t+.10);o.connect(g);g.connect(c.destination);o.start(t);o.stop(t+.105)})};if(c.state===\'suspended\')c.resume().then(play).catch(()=>{});else play()}catch{}}\n'+s+h[b:]
h=h.replace("</style>",'.option-audio{display:flex;gap:6px;align-items:stretch}.answer-option{flex:1;min-width:0}.pronounce{min-width:44px;color:#1b607b;background:#e2f4ff;vertical-align:middle}.pronounce svg{display:inline-block;vertical-align:middle}.question-prompt .pronounce{margin:6px 0}.answer-right{background:#dff4e7!important;border-color:#4d9470!important}.answer-wrong{background:#ffe4dc!important;border-color:#c67665!important}'+"</style>",1)
out=p.parent/"quiz-audio-update"
out.mkdir(exist_ok=True)
(out/"index.html").write_text(h,encoding="utf-8")
print(out/"index.html")
