/* ===== engine28_lip.js (2026-12-28): phoneme-based lip-sync.
 If the words file carries viseme data (tools/lipsync.py adds it as the 5th element of every word) the speaking mouth follows it, 2-3 frames ahead of the audio.
 Words without data fall back to the old syllable cycle. ===== */
(function(){
const LEAD=.055,_tm=talkMouth;
talkMouth=function(T,n){let on=false;for(const [a,b] of T)if(n>=a&&n<=b)on=true;if(!on)return 'X';
 const m=n+LEAD;let w=null;for(const x of WORDS){if(x[0]<=m&&m<x[1]){w=x;break}}
 if(!w||!w[4])return _tm(T,n);
 const d=m-w[0];let v='X';for(const [dt,s] of w[4]){if(d>=dt)v=s}
 // closing the lips just before the next word starts a bilabial reads best; short gap before the next word -> keep neutral
 return v};
})();
