/* PLAY-beta origin-shared storage namespace. Never read or remove unprefixed PLAY keys. */
(function(root){
  'use strict';
  const prefix='PLAY-beta:v1:';
  function isolated(getStore){
    function keys(){const store=getStore(), out=[];for(let i=0;i<store.length;i++){const k=store.key(i);if(typeof k==='string'&&k.startsWith(prefix))out.push(k.slice(prefix.length));}return out;}
    return Object.freeze({getItem(k){return getStore().getItem(prefix+String(k));},setItem(k,v){getStore().setItem(prefix+String(k),String(v));},removeItem(k){getStore().removeItem(prefix+String(k));},clear(){for(const k of keys())getStore().removeItem(prefix+k);},key(i){return keys()[i]??null;},get length(){return keys().length;}});
  }
  Object.defineProperties(root,{playBetaLocalStorage:{value:isolated(()=>root.localStorage)},playBetaSessionStorage:{value:isolated(()=>root.sessionStorage)},PLAY_BETA_STORAGE_PREFIX:{value:prefix}});
})(window);
