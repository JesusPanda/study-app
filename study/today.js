(window.IBfolioPages ||= {}).today = (() => {
  'use strict';
  let kit;
  return {title:'Today',init(k) {kit = k;},open(args,query,current) {kit.show('<h1>Today</h1>');}};
})();
