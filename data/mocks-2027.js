// Topic lists behind the "Mocks 2027" page (#/mocks-2027).
//
// WHEN A SUBJECT IS ADDED TO data/subjects.json, ADD ITS SL AND HL PLANS HERE TOO.
// Without a plan the subject still shows up, but people have to pick every topic themselves.
//
// Each plan lists syllabus subtopic codes for work taught from September to December of DP1.
//   source 'class' = matches class tests and class work
//          'level' = same class units, adjusted for the other level
//          'guess' = estimate from published DP1 outlines and the IB's recommended hours
// Run `node tests/mocks.cjs` after editing. It checks every code against the syllabus.
window.IBFOLIO_MOCKS = (() => {
  'use strict';
  const mathCore = ['SL 1.1','SL 1.2','SL 1.3','SL 1.4','SL 1.5','SL 1.6','SL 1.7','SL 1.8','SL 1.9',
    'SL 2.1','SL 2.2','SL 2.3','SL 2.4','SL 2.5','SL 2.6','SL 2.7'];
  const mathAiCore = ['SL 1.1','SL 1.2','SL 1.3','SL 1.4','SL 1.5','SL 1.6','SL 1.7','SL 1.8',
    'SL 2.1','SL 2.2','SL 2.3','SL 2.4','SL 2.5','SL 2.6'];
  const chemistry = ['S1.1','S1.2','S1.3','S1.4','S1.5','S2.1','S2.2','S2.3','S2.4','S3.1','R2.1'];
  const biology = ['A1.1','A1.2','B1.1','B1.2','A2.2','B2.1','B2.2','B2.3','C1.1','C1.2','C1.3'];
  const ess = ['1.1','1.2','1.3','2.1','2.2','2.3','2.4','2.5'];
  const business = ['1.1','1.2','1.3','1.4','1.5','1.6','2.1','2.2','2.3','2.4'];
  return {
    id:'mocks2027',
    name:'Mocks 2027',
    when:'January 2027',
    // The landing page stops inviting new people after this date. Saved mocks stay available.
    inviteUntil:'2027-02-01',
    // Draft timetable: date, start, subject, paper, then minutes at HL and SL (0 = not taken at that level).
    // Set draft to false once the final timetable is confirmed. Subjects without a row just show no exams.
    exams:{draft:true, rows:[
      ['2027-01-11','14:00','economics','Paper 2',105,105],
      ['2027-01-12','14:00','math-ai','Paper 1',90,90],
      ['2027-01-12','14:00','math-aa','Paper 1',120,90],
      ['2027-01-13','08:30','ess','Paper 2',150,120],
      ['2027-01-13','08:30','biology','Paper 2',150,90],
      ['2027-01-13','08:30','physics','Paper 2',150,90],
      ['2027-01-13','14:00','math-ai','Paper 2',90,90],
      ['2027-01-13','14:00','math-aa','Paper 2',120,90],
      ['2027-01-14','09:00','chemistry','Paper 1',120,90],
      ['2027-01-14','11:50','economics','Paper 1',75,75],
      ['2027-01-14','14:00','ess','Paper 1',120,60],
      ['2027-01-14','14:00','biology','Paper 1',120,90],
      ['2027-01-14','14:00','physics','Paper 1',120,90],
      ['2027-01-15','09:00','chemistry','Paper 2',150,90],
      ['2027-01-15','11:50','economics','Paper 3',60,0],
      ['2027-01-15','14:00','business-management','Paper 1',90,90],
      ['2027-01-18','11:50','business-management','Paper 2',105,90]
    ]},
    plans:{
      'math-aa/sl':{source:'class', topics:mathCore,
        note:'In SL 2.7, focus on quadratic equations and inequalities.'},
      'math-aa/hl':{source:'guess', topics:[...mathCore,'AHL 1.10','AHL 1.15','AHL 2.12']},
      'math-ai/sl':{source:'guess', topics:mathAiCore},
      'math-ai/hl':{source:'guess', topics:[...mathAiCore,'AHL 1.9','AHL 1.10','AHL 1.11','AHL 2.7','AHL 2.8','AHL 2.9']},
      'physics/sl':{source:'level', topics:['A.1','A.2','A.3','B.1','B.2','B.3']},
      'physics/hl':{source:'class', topics:['A.1','A.2','A.3','A.4','B.1','B.2','B.3'],
        note:'A.5 Relativity is left out. Add it if your class has covered it.'},
      'chemistry/sl':{source:'class', topics:chemistry},
      'chemistry/hl':{source:'level', topics:chemistry},
      'biology/sl':{source:'guess', topics:biology},
      'biology/hl':{source:'guess', topics:[...biology,'A2.1','A2.3']},
      'ess/sl':{source:'guess', topics:ess},
      'ess/hl':{source:'guess', topics:[...ess,'3.1']},
      'economics/sl':{source:'level', topics:['1.1','1.2','2.1','2.2','2.3','2.5','2.6','2.7','2.8','2.9']},
      'economics/hl':{source:'class', topics:['1.1','1.2','2.1','2.2','2.3','2.4','2.5','2.6','2.7','2.8','2.9','2.10'],
        note:'2.11 Market power and 2.12 Equity are left out. Add them if your class has covered them.'},
      'business-management/sl':{source:'guess', topics:business},
      'business-management/hl':{source:'guess', topics:[...business,'2.5']}
    }
  };
})();
