/* Render only MkDocs math nodes, no CDN, no trusted TeX HTML commands. */
(function(){
  function render(){
    if(!window.katex)return;
    document.querySelectorAll(".arithmatex:not([data-har-math])").forEach(function(el){
      const text=el.textContent.trim();
      const block=text.startsWith("\\[")&&text.endsWith("\\]");
      const inline=text.startsWith("\\(")&&text.endsWith("\\)");
      if(!block&&!inline)return;
      const tex=text.slice(2,-2);
      try{window.katex.render(tex,el,{displayMode:block,throwOnError:false,trust:false,maxExpand:1000,maxSize:20});el.dataset.harMath="rendered";}
      catch(e){el.textContent=text;el.dataset.harMath="failed";}
    });
  }
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",render);else render();
  if(typeof document$!=="undefined")document$.subscribe(render);
})();