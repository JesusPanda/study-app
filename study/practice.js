(window.IBfolioPages ||= {}).practice = (() => {
  'use strict';
  let kit;
  return {title:'Practice',init(k) {kit = k;},open(args,query,current) {kit.show('<h1>Practice</h1>');}};
})();
