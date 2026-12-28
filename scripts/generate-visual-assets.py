import os
A=os.path.expanduser('~/workspace/stormbreaker-repo/assets')
os.makedirs(A,exist_ok=True)
def w(n,s): open(os.path.join(A,n),'w').write(s); print(n,len(s))
BOLT="M70 8 L28 78 L58 78 L42 132 L102 52 L68 52 Z"
def hero(dark):
    bg="#0d1117" if dark else "#f6f8fa"; fg="#f0f6fc" if dark else "#0d1117"; mut="#8b949e" if dark else "#57606a"; card="#161b22" if dark else "#ffffff"; line="#30363d" if dark else "#d0d7de"
    dots="".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#58a6ff" opacity="0.18"/>' for x in range(40,1200,56) for y in range(30,420,56))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="420" viewBox="0 0 1200 420" role="img" aria-label="Stormbreaker: Execute. Slice. Prove.">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1f6feb"/><stop offset=".55" stop-color="#58a6ff"/><stop offset="1" stop-color="#bc8cff"/></linearGradient>
<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#79c0ff"/><stop offset="1" stop-color="#1f6feb"/></linearGradient></defs>
<rect width="1200" height="420" rx="24" fill="{bg}"/><rect width="1200" height="420" rx="24" fill="none" stroke="{line}"/>
{dots}
<g transform="translate(92,92) scale(1.55)"><path d="{BOLT}" fill="url(#b)"><animate attributeName="opacity" values="1;.72;1" dur="2.8s" repeatCount="indefinite"/></path></g>
<text x="300" y="168" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="72" font-weight="700" letter-spacing="2" fill="{fg}">STORM<tspan fill="url(#g)">BREAKER</tspan></text>
<text x="304" y="222" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="30" fill="{mut}">Execute. Slice. Prove.</text>
<text x="304" y="268" font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif" font-size="23" fill="{mut}">Recover real logic from protected code, without reading the decoys.</text>
<g font-family="ui-monospace,Menlo,Consolas,monospace" font-size="19">
<rect x="304" y="300" width="218" height="42" rx="21" fill="{card}" stroke="{line}"/><text x="330" y="328" fill="#58a6ff">15 primitives</text>
<rect x="538" y="300" width="232" height="42" rx="21" fill="{card}" stroke="{line}"/><text x="564" y="328" fill="#3fb950">17 format playbooks</text>
<rect x="786" y="300" width="252" height="42" rx="21" fill="{card}" stroke="{line}"/><text x="812" y="328" fill="#bc8cff">differential proof</text></g>
<rect x="0" y="0" width="1200" height="5" fill="url(#g)"/></svg>'''
w('hero-dark.svg',hero(True)); w('hero-light.svg',hero(False))
w('logo.svg',f'''<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256" role="img" aria-label="Stormbreaker logo"><defs><linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#79c0ff"/><stop offset="1" stop-color="#1f6feb"/></linearGradient></defs><rect width="256" height="256" rx="56" fill="#0d1117"/><rect width="256" height="256" rx="56" fill="none" stroke="#30363d"/><g transform="translate(48,34) scale(1.32)"><path d="{BOLT}" fill="url(#b)"><animate attributeName="opacity" values="1;.75;1" dur="2.8s" repeatCount="indefinite"/></path></g></svg>''')
# terminal demo animated
lines=[("$ npx skills add x64vbhv/stormbreaker","#f0f6fc"),("  skill installed: stormbreaker","#8b949e"),("","#fff"),("$ agent: recover the pricing logic from this artifact I own","#f0f6fc"),("  pre-pass      bait stripped, names quarantined","#58a6ff"),("  coverage      33/176 functions decide, rest decoys","#bc8cff"),("  decoder       constants exact via oracle","#58a6ff"),("  proof         1200/1200 held-out, mutant 960/1200","#3fb950"),("  verdict       reconstruction proven, limits reported","#3fb950")]
rows=""
for i,(t,c) in enumerate(lines):
    rows+=f'<text x="36" y="{96+i*38}" fill="{c}" opacity="0">{t}<animate attributeName="opacity" values="0;1" begin="{i*0.7:.1f}s" dur="0.3s" fill="freeze"/></text>'
w('terminal-demo.svg',f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="470" viewBox="0 0 1000 470" role="img" aria-label="Terminal demonstration: install Stormbreaker, recover logic, prove 1200 of 1200">
<rect width="1000" height="470" rx="18" fill="#0d1117"/><rect width="1000" height="52" rx="18" fill="#161b22"/>
<circle cx="34" cy="26" r="8" fill="#f85149"/><circle cx="62" cy="26" r="8" fill="#d29922"/><circle cx="90" cy="26" r="8" fill="#3fb950"/>
<text x="500" y="33" text-anchor="middle" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="17" fill="#8b949e">stormbreaker — authorized artifact</text>
<g font-family="ui-monospace,Menlo,Consolas,monospace" font-size="21">{rows}</g>
<rect x="36" y="428" width="13" height="24" fill="#58a6ff"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect></svg>''')
# architecture
steps=[("Pre-pass","strip bait","#1f6feb"),("Behavior map","black-box first","#1f6feb"),("Coverage","what decides","#8957e5"),("Sink slice","discard decoys","#8957e5"),("Decoder oracle","exact constants","#8957e5"),("Reconstruct","rename by evidence","#238636"),("Proof","differential + mutant","#238636")]
boxes=""
for i,(t,s,c) in enumerate(steps):
    x=24+i*168
    boxes+=f'<rect x="{x}" y="70" width="148" height="104" rx="14" fill="#161b22" stroke="{c}" stroke-width="2"/><text x="{x+74}" y="112" text-anchor="middle" font-size="17" font-weight="700" fill="#f0f6fc">{t}</text><text x="{x+74}" y="142" text-anchor="middle" font-size="15" fill="#8b949e">{s}</text>'
    if i<6: boxes+=f'<path d="M{x+150} 122 L{x+166} 122" stroke="#58a6ff" stroke-width="3"/><path d="M{x+160} 114 L{x+168} 122 L{x+160} 130 Z" fill="#58a6ff"/>'
w('architecture.svg',f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="250" viewBox="0 0 1200 250" role="img" aria-label="Stormbreaker pipeline: pre-pass, behavior map, coverage, sink slice, decoder oracle, reconstruct, proof">
<rect width="1200" height="250" rx="18" fill="#0d1117"/><text x="24" y="42" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="21" fill="#58a6ff">the counter-method, in order</text>
<g font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif">{boxes}</g>
<text x="24" y="222" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16" fill="#8b949e">fail-closed: no differential proof, no done claim</text></svg>''')
# benchmark chart dark/light
data=[("Blind analyst held-out",100,"6000/6000","#3fb950"),("AgentRE-Bench main",100,"1.0000/1.0","#3fb950"),("With skill A/B held-out",100,"1200/1200","#58a6ff"),("JsDeObs official exe",98.3,"59/60","#3fb950"),("State machine grid",100,"1482/1482","#58a6ff"),("VM + fake dispatcher",100,"557/557","#58a6ff"),("js-confuser simplified",100,"303/303","#58a6ff"),("Without skill A/B",40.9,"491/1200","#f85149")]
def chart(dark):
    bg="#0d1117" if dark else "#ffffff"; fg="#f0f6fc" if dark else "#0d1117"; mut="#8b949e" if dark else "#57606a"; track="#21262d" if dark else "#eaeef2"
    rows=""
    for i,(label,val,note,c) in enumerate(data):
        y=118+i*64; bw=int(500*val/100)
        rows+=f'<text x="36" y="{y+24}" font-size="20" fill="{fg}">{label}</text><rect x="420" y="{y}" width="500" height="34" rx="9" fill="{track}"/><rect x="420" y="{y}" width="{bw}" height="34" rx="9" fill="{c}"/><text x="940" y="{y+24}" font-size="20" fill="{c}">{note}</text>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="684" viewBox="0 0 1120 684" role="img" aria-label="Benchmark standing chart with verified results and limits in BENCHMARKS.md">
<rect width="1120" height="684" rx="18" fill="{bg}"/>
<text x="36" y="54" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="34" font-weight="700" fill="{fg}">Benchmark standing</text>
<text x="36" y="88" font-size="19" fill="{mut}">measured, differential-graded, negative controls · green public/blind · blue own-sample</text>
<g font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif">{rows}</g>
<text x="36" y="656" font-size="17" fill="{mut}">Limits per row in BENCHMARKS.md. Paper ceilings are not plotted as scores.</text></svg>'''
w('benchmark-dark.svg',chart(True)); w('benchmark-light.svg',chart(False))
# feature strip
feats=[("Coverage","#58a6ff"),("Sink slicing","#bc8cff"),("Decoder oracles","#58a6ff"),("VM pricing","#d29922"),("Diff. proof","#3fb950"),("Fail-closed","#f85149")]
cells=""
for i,(t,c) in enumerate(feats):
    x=16+i*196
    cells+=f'<rect x="{x}" y="18" width="180" height="76" rx="14" fill="#161b22" stroke="#30363d"/><path d="M{x+24} 34 L{x+14} 58 L{x+28} 58 L{x+20} 80 L{x+44} 50 L{x+30} 50 Z" fill="{c}"/><text x="{x+56}" y="62" font-size="15" fill="#f0f6fc">{t}</text>'
w('features.svg',f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="112" viewBox="0 0 1200 112" role="img" aria-label="Features: coverage witness, sink slicing, decoder oracles, VM pricing, differential proof, fail-closed"><rect width="1200" height="112" rx="16" fill="#0d1117"/><g font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif">{cells}</g></svg>''')
w('footer.svg',f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="120" viewBox="0 0 1200 120" role="img" aria-label="Stormbreaker footer: Execute. Slice. Prove.">
<rect width="1200" height="120" fill="#0d1117"/><rect width="1200" height="4" fill="#1f6feb"/>
<g transform="translate(520,18) scale(0.42)"><path d="{BOLT}" fill="#58a6ff"/></g>
<text x="600" y="102" text-anchor="middle" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="19" fill="#8b949e">Execute. Slice. Prove. · authorized artifacts only</text></svg>''')
