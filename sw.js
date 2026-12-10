/* صدقة جارية — service worker
   Deliberately caches nothing. The app's update channel is index.html +
   version.json + apk.json + the APK itself, all served from this origin, so a
   cache here could hand an old web layer to the updater. This worker only
   takes control and clears anything a previous worker left behind. */
self.addEventListener('install', function(){ self.skipWaiting(); });
self.addEventListener('activate', function(e){
  e.waitUntil((async function(){
    try{
      var keys = await caches.keys();
      await Promise.all(keys.map(function(k){ return caches.delete(k); }));
    }catch(err){}
    try{ await self.clients.claim(); }catch(err){}
  })());
});
/* no fetch handler on purpose: every request goes straight to the network */
