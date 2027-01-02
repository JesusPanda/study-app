// Number drills: each generator makes a fresh question every time. Drill items of type "number" name one in gen.
// A generator gets rand and returns {q,answer,unit,e}. rand(min,max,step) gives a number, rand.pick(list) an item.
// Optional: tolerance, the allowed relative error (0.02 when missing). Use 0 when only the exact number is right.
window.IBfolioNumbers = {};
