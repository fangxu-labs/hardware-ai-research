/* Fangxu original scenario calculator, Apache-2.0. Decimal units. */
(function(root,factory){const api=factory();if(typeof module==="object"&&module.exports)module.exports=api;else root.HarPlanning=api;})(globalThis,function(){
"use strict";
function n(x,name){if(typeof x!=="number"||!Number.isFinite(x)||x<0)throw Error(name+" must be finite and nonnegative");return x;}
function pos(x,name){n(x,name);if(!x)throw Error(name+" must be positive");return x;}
function finite(obj){if(Object.values(obj).some(x=>!Number.isFinite(x)))throw Error("result outside numeric range");return obj;}
function power(x){const k=n(x.kw,"IT kW"),u=n(x.util,"mean load fraction"),p=pos(x.pue,"PUE"),h=pos(x.hours,"annual hours"),r=n(x.rate,"electricity rate");if(u>1||p<1||h>8784)throw Error("load<=1, PUE>=1, hours<=8784");const it=k*u*h,facility=it*p;return finite({itKwh:it,facilityKwh:facility,electricity:facility*r});}
function tco(x){const y=pos(x.years,"years"),out=pos(x.output,"annual output tokens"),input=n(x.input,"annual input tokens"),c=n(x.capex,"capex"),f=n(x.fixed,"annual fixed"),a=n(x.apiFixed,"annual API fixed"),ir=n(x.inRate,"input rate"),or=n(x.outRate,"output rate");const local=c+y*(f+power(x).electricity),api=y*(a+input/1e6*ir+out/1e6*or);return finite({local,api,localPerMillionOutput:local/y/out*1e6,apiPerMillionOutput:api/y/out*1e6});}
function transfer(x){const gb=n(x.gb,"GB"),rate=pos(x.gbps,"Gb/s")/8,eff=pos(x.eff,"efficiency");if(eff>1)throw Error("efficiency<=1");return finite({lineGBs:rate,idealSeconds:gb/rate,scenarioSeconds:gb/(rate*eff)});}
return {power,tco,transfer};});