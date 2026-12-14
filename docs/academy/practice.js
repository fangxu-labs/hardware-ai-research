/* Original numeric self-assessment. No credentials, telemetry or saved learner data. */
(function(root,factory){const api=factory();if(typeof module==="object"&&module.exports)module.exports=api;else root.HarPracticeScore=api;})(globalThis,function(){
"use strict";
function grade(items,answers){return items.map(q=>{const v=answers[q.id];const submitted=typeof v==="string"&&v.trim()!=="";const n=submitted?Number(v):NaN;return {id:q.id,submitted,correct:Number.isFinite(n)&&Math.abs(n-q.answer)<=q.tolerance+1e-12};});}
function result(items,answers){const rows=grade(items,answers);return {correct:rows.filter(x=>x.correct).length,submitted:rows.filter(x=>x.submitted).length,total:rows.length,rows};}
return {grade,result};});