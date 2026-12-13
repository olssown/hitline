(()=>{const bc=new BroadcastChannel('mockpeer');const peers={};
class Conn{constructor(peer,remote,cid){this.peer=peer;this.remote=remote;this.cid=cid;this.h={};this.open=false}
 on(e,f){(this.h[e]=this.h[e]||[]).push(f);return this}emit(e,...a){(this.h[e]||[]).forEach(f=>f(...a))}
 send(d){bc.postMessage({k:'data',to:this.remote,from:this.peer.id,cid:this.cid,d:JSON.parse(JSON.stringify(d))})}
 close(){bc.postMessage({k:'close',to:this.remote,from:this.peer.id,cid:this.cid});this.open=false;this.emit('close')}}
class Peer{constructor(id){if(typeof id==='object')id=null;this.id=id||'anon'+Math.random().toString(36).slice(2,8);this.h={};this.conns={};this.open=false;peers[this.id]=this;
 setTimeout(()=>{this.open=true;this.emit('open',this.id)},30)}
 on(e,f){(this.h[e]=this.h[e]||[]).push(f);return this}once(e,f){const g=(...a)=>{this.h[e]=this.h[e].filter(x=>x!==g);f(...a)};return this.on(e,g)}
 emit(e,...a){(this.h[e]||[]).forEach(f=>f(...a))}
 connect(remote){const cid=Math.random().toString(36).slice(2);const c=new Conn(this,remote,cid);this.conns[cid]=c;bc.postMessage({k:'connect',to:remote,from:this.id,cid});return c}
 destroy(){this.destroyed=true}reconnect(){}}
bc.onmessage=({data:m})=>{const me=Object.values(peers).find(p=>p.id===m.to);if(!me)return;
 if(m.k==='connect'){const c=new Conn(me,m.from,m.cid);c.open=true;me.conns[m.cid]=c;me.emit('connection',c);bc.postMessage({k:'ack',to:m.from,from:me.id,cid:m.cid});setTimeout(()=>c.emit('open'),5)}
 if(m.k==='ack'){const c=me.conns[m.cid];if(c){c.open=true;c.emit('open')}}
 if(m.k==='data'){const c=me.conns[m.cid];if(c)c.emit('data',m.d)}
 if(m.k==='close'){const c=me.conns[m.cid];if(c){c.open=false;c.emit('close')}}};
window.Peer=Peer;})();
