# Figure specs

Give a figure as `{"name": "fig1", "kind": "graph|chart|geometry|scatterplot|other", "alt": "...", "spec": {...}}` and place
`![<same alt>](new:fig1)` on its own line in `passage` (Reading and Writing) or `stem` (Math), or in a choice. The linter draws it
exactly from the spec. Alt text describes all that is visible (axes, ranges, labels, readable values) without solving the question.

- `{"type":"graph","x":[xmin,xmax,gridstep],"y":[ymin,ymax,gridstep],"xnum":2,"ynum":2,"curves":[{"expr":"-(x-2)**2+5","domain":[0,4],"dashed":false}],
  "segments":[{"points":[[0,1],[4,3]]}],"points":[{"at":[2,5],"label":"(2, 5)","offset":[10,-10],"open":false}],"regions":[{"points":[[..],..]}],
  "labels":[{"at":[3,4],"text":"f","italic":true}],"xlabel":"Time (hours)","ylabel":"Depth (meters)","title":null,"equal":false}`
  xnum/ynum: which multiples get numbers. Omit xlabel/ylabel for plain x and y axes. Expressions are Python in x (sqrt, exp, abs, ...). Curves are
  clipped to the frame. Points a student must read should be on grid intersections.
- `{"type":"bar" or "line","title":"...","categories":["A","B"],"y":[0,50,10],"ylabel":"...","xlabel":"...","series":[{"name":"2019","values":[10,20]}]}`
  (up to 3 series, up to 6 categories; keep labels short).
- `{"type":"scatter","x":[0,20,2],"y":[0,100,10],"xnum":4,"ynum":20,"xlabel":"...","ylabel":"...","data":[[2,90],...],"fit":[slope,intercept],"fit_domain":[0,20]}` (`fit` optional)
- `{"type":"geometry","points":{"A":[0,0],"B":[8,0],"C":[0,6]},"segments":[["A","B",{"label":"8","side":-1,"ticks":1,"dashed":false,"arrow":"end|start|both"}]],
  "right":[["A","B","C"]],"angles":[{"at":"B","from":"A","to":"C","label":"x°","r":26,"gap":20}],"circles":[{"center":"O","r":5,"shade":false}],
  "ellipses":[{"center":"O","rx":4,"ry":1,"dashed":false}],"shade":[["A","B","C"]],"names":{"A":true,"B":[12,-8]},"dots":["O"],
  "labels":[{"at":[1,2],"text":"..."}],"note":true}`
  `right` is [vertex, end1, end2]. `side` 1/-1 chooses the side of the segment for its label. `names` true puts the letter away from the center; or give a pixel offset.
  `note` true prints "Note: Figure not drawn to scale." Draw the angles and lengths consistently with the data anyway (never contradict them).
