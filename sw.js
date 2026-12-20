const C='hsk-v21';const F=['./','index.html','exams.json','grammar.json','bushou.json','videos.json','examples.json','hanzi-writer.min.js','strokes.json','manifest.webmanifest','icon-192.png','icon-512.png','apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(u=>new Request(u,{cache:'reload'})))));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!=C).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
const put=(req,res)=>{if(res.ok&&(res.type=='basic'||res.type=='cors')){const cp=res.clone();caches.open(C).then(c=>c.put(req,cp))}return res};
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!='GET')return;
  // trang chính: lấy bản mới trên mạng trước, mất mạng mới dùng bản lưu
  if(r.mode=='navigate'||r.url.endsWith('.html')){e.respondWith(fetch(r,{cache:'no-store'}).then(res=>put(r,res)).catch(()=>caches.match(r).then(m=>m||caches.match('index.html'))));return}
  e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>put(r,res))))});
