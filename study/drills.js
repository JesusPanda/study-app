(window.IBfolioPages ||= {}).drills = (() => {
  'use strict';
  let kit;
  return {title:'Drills',init(k) {kit = k;},open(args,query,current) {kit.show('<h1>Drills</h1>');}};
})();
