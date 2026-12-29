#!/usr/bin/env python3
"""Package the immutable PLAY candidate into a separate same-origin GitHub Pages app."""
import hashlib,json,re,shutil,sys,subprocess
from pathlib import Path
src=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=True)
subprocess.run([sys.executable,str(src/'tests/build_brl_rl_weights.py'),'--verify',str(src/'brl/rl-2c470d9332c0a3949ff3dab5f5c658abc2caf3458e8a25129a124fbabfc55451.bin')],check=True)
sl='sl-96cc4c3c993d168657e216b8b3bf3ebb681493b965dd6c908ecdee14d45b375f.bin'
assert hashlib.sha256((src/'brl'/sl).read_bytes()).hexdigest()==sl[3:-4]
assert (src/'brl'/sl).stat().st_size==14725276
build=subprocess.check_output(['git','-C',str(src),'rev-parse','--short=8','HEAD'],text=True).strip()
assert re.fullmatch(r'[0-9a-f]{8}',build)
for p in src.iterdir():
 if p.name in {'.git','.github','tests','_site','bidding-engine.js','admin','diag','donnes_export'}or p.suffix=='.md':continue
 dest=out/p.name
 if p.is_dir():shutil.copytree(p,dest,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.md','brl-keycard-experiment.js'))
 elif p.is_file():shutil.copy2(p,dest)
# Namespace all application storage access (including dynamic key enumeration).
for name in ['app.js','session-storage.js','network-guard.js']:
 p=out/name;s=p.read_text();s=re.sub(r'\blocalStorage\b','playBetaLocalStorage',s);s=re.sub(r'\bsessionStorage\b','playBetaSessionStorage',s)
 if name=='app.js':
  assert s.count("const PLAY_APP_BUILD = 'source';")==1
  s=s.replace("const PLAY_APP_BUILD = 'source';",f"const PLAY_APP_BUILD = '{build}';")
  brlflag='const BRL_RL_BETA_BUILD = false;'
  assert s.count(brlflag)==1;s=s.replace(brlflag,'const BRL_RL_BETA_BUILD = true;')
  stableflag='const PLAY_BETA_SL_ONLY_MENU = false;'
  assert s.count(stableflag)==1;s=s.replace(stableflag,'const PLAY_BETA_SL_ONLY_MENU = true;')
  flag='const CREOLE_SEF_BETA_BUILD = false;'
  assert s.count(flag)==1;s=s.replace(flag,'const CREOLE_SEF_BETA_BUILD = true;')
  old="if (document.body.classList.contains('on-landing-screen') && ([PLAY_RECENT_ROOMS_KEY, HOST_GAME_STATE_INDEX_KEY].includes(event.key) || String(event.key||'').startsWith(HOST_ROOM_PREFIX) || String(event.key||'').startsWith(HOST_ROOM_META_PREFIX))) checkForResumableHostSession();"
  new="const physicalKey = String(event.key || '');\n        if (!physicalKey.startsWith(PLAY_BETA_STORAGE_PREFIX)) return;\n        const betaKey = physicalKey.slice(PLAY_BETA_STORAGE_PREFIX.length);\n        if (document.body.classList.contains('on-landing-screen') && ([PLAY_RECENT_ROOMS_KEY, HOST_GAME_STATE_INDEX_KEY].includes(betaKey) || betaKey.startsWith(HOST_ROOM_PREFIX) || betaKey.startsWith(HOST_ROOM_META_PREFIX))) checkForResumableHostSession();"
  assert s.count(old)==1;s=s.replace(old,new)
 p.write_text(s)
# Both public addresses must produce the exact same beta-only direct PeerJS ID.
# Retain the established local/session storage and model-cache identifiers.
p=out/'peer-connection.js';s=p.read_text();old=r'/(?:^|\/)PLAY-beta(?:\/|$)/i';new=r'/(?:^|\/)(?:PLAY-beta|play2)(?:\/|$)/i'
assert s.count(old)+s.count(new)==1
if old in s:p.write_text(s.replace(old,new))
shutil.copy2(Path(__file__).parent/'beta-storage.js',out/'beta-storage.js')
p=out/'brl'/'brl-engine.js';s=p.read_text();flag='const SL_LOCAL_ASSET_BUILD = false;';assert s.count(flag)==1;p.write_text(s.replace(flag,'const SL_LOCAL_ASSET_BUILD = true;'))
p=out/'index.html';s=p.read_text();assert s.count('name="play-shell-build" content="source"')==1;s=s.replace('name="play-shell-build" content="source"',f'name="play-shell-build" content="{build}"');old='<script defer src="bidding-rules.js"></script>';assert s.count(old)==1;s=s.replace(old,'<script defer src="beta-storage.js"></script>\n'+old)
s=s.replace('<title>Table d\'enchères — Bridge à distance</title>', '<title>PLAY BÊTA — Enchères</title>\n<meta name="robots" content="noindex, nofollow">').replace('content="Enchères">','content="PLAY Bêta">').replace('<h1>Table d\'enchères</h1>', '<h1>PLAY BÊTA — Table d\'enchères</h1>\n            <p class="tagline">Environnement de test distinct • Créez une nouvelle salle de test.</p>')
p.write_text(s)
p=out/'solo.html';solo=p.read_text();assert 'beta-storage.js' in solo and 'solo-mode.js' in solo and 'solo-guard.js' in solo
solo=re.sub(r'<title>[^<]+</title>','<title>PLAY BÊTA — Solo local</title><meta name="robots" content="noindex, nofollow">',solo,count=1)
p.write_text(solo)
# Never render the retired choices even before the app scripts execute.
for name in ['index.html','solo.html']:
 p=out/name;s=p.read_text()
 s,n=re.subn(r'\s*<option value="(?:creole-auto|brl-rl)"[^>]*>[^<]*</option>','',s);assert n==2
 old='<option value="brl-sl">BRL</option>';assert s.count(old)==1
 s=s.replace(old,'<option value="brl-sl" selected>BRL-SL (WBridge5)</option>')
 s=s.replace('MOTEURS ROBOTS : Pons, BRL, Creole SEF','MOTEURS ROBOTS : Pons, BRL-SL (WBridge5)')
 p.write_text(s)
p=out/'manifest.json';m=json.loads(p.read_text());m['name']='PLAY Bêta — Enchères';m['short_name']='PLAY Bêta';m['id']='./';p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
p=out/'sw.js';s=p.read_text();s,n=re.subn(r"const CACHE_NAME = '[^']+';","const CACHE_NAME = 'play-beta-v26-sl-alerts-preload';",s,count=1);assert n==1
assert s.count('const BRL_RL_BETA_SW = false;')==1;s=s.replace('const BRL_RL_BETA_SW = false;','const BRL_RL_BETA_SW = true;')
s=s.replace("'./app.js',","'./app.js',\n    './beta-storage.js',\n    './solo.html',\n    './solo-guard.js',\n    './solo-mode.js',",1).replace('.filter((name) => name !== CACHE_NAME)',".filter((name) => name.startsWith('play-beta-') && name !== CACHE_NAME)")
# Never inspect/navigate other same-origin windows, even for an update.
start=s.index('            // Rattrapage d\'une page');end=s.index('        })()',start);s=s[:start]+s[end:]
s=s.replace('await caches.match(request);','await (await caches.open(CACHE_NAME)).match(request);').replace('await caches.match(request, { ignoreSearch: isSameOrigin });','await (await caches.open(CACHE_NAME)).match(request, { ignoreSearch: isSameOrigin });')
p.write_text(s)
assert "name.startsWith('play-beta-')" in s and 'clients.matchAll' not in s and 'client.navigate' not in s
assert 'beta-storage.js' in (out/'index.html').read_text() and 'beta-storage.js' in s
for name in ['app.js','session-storage.js','network-guard.js']:
 assert not re.search(r'\b(?:localStorage|sessionStorage)\s*\.',(out/name).read_text()),name
print('PLAY-beta package isolated: local/session storage prefix, scoped cache, no navigation of production clients')
