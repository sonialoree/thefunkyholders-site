"""Candle data for the site generator (names, texts and colours are drafts)."""
LI,WH,OR,MA,BK,CH,CR,CO,TE,PU,BL,RD,BLUSH='Lilac','White','Orange','Mauve','Black','Chocolate','Cream','Coral','Teal','Purple','Blue','Red','Blush'
HEX={LI:'#c7a5ff',WH:'#f3efe8',OR:'#ff9a4d',MA:'#a98aa0',BK:'#1b1b1d',CH:'#7a4a3a',CR:'#f3ead8',CO:'#ee7b6a',TE:'#7fcdc8',PU:'#6f55a8',BL:'#2a6fd6',RD:'#e0243a',BLUSH:'#f2a7b0'}
C=[
('sweet-lilac','Sweet tin · Lilac','sweet','Sweet tin','A tiny bakery window in a tin.','A matte black tin topped with a little sweet shop made of wax: a swirled ring, whipped swirls, a waffle, a heart and a wrapped sweet — all in soft lilac and mauve.',[LI,MA,BK],['dessert-lilac-angle','dessert-lilac-top']),
('bell','Christmas bell','winter','Figure','Ring in the season.','A lilac bell with a snowy cream top, holly leaves and berries, and a swirly “Merry Christmas” on the front.',[LI,CR],['bell-lilac','bell-night']),
('shell','Sea shell','vessels','Vessel','A little ocean on the table.','A white sea shell holding ocean-blue wax, blue glitter and tiny shells.',[WH,BL],['shell-lit','shell-blue']),
('sweet-duo','Sweet tin · Lilac & orange','sweet','Sweet tin','Lilac swirls, sunny orange.','The same sweet-shop idea with a sunnier twist: a waffle-patterned heart, whipped swirls and a drizzled treat in lilac, plus an orange ring and waffle for a pop of colour.',[LI,OR,MA,BK],['dessert-duo-angle','dessert-duo-top','dessert-duo-sun']),
('snowman','Knit snowman','winter','Figure','Too cosy to melt.','A snowman in a cable-knit sweater, bobble hat and a scarf dotted with tiny snowflakes. Shown in lilac and white.',[LI,WH],['snowman-lilac','snow-set-grey','snow-set-glow']),
('origami','Origami sphere','shapes','Shape','Sharp folds, soft glow.','A sphere of sharp triangular facets, like folded paper. In deep purple.',[PU],['origami-sphere']),
('stone-bowl','Stone bowl','vessels','Vessel','Quiet, rugged, warm.','A black-and-white, stone-effect bowl with a matching lid — the flame glows warm inside.',[BK,WH],['bowl-lit-2','bowl-lit-1','sphere-closed']),
('mittens','Knit mittens','winter','Figure','Warm hands, warm glow.','Chunky cable-knit mittens with a braided centre line and a ribbed cuff. In lilac and white.',[LI,WH],['mittens-pair','mitten-white']),
('cubes','Bubble cubes','shapes','Shape','Pop art for your shelf.','Cubes made of round bubbles, in two sizes. In teal and lilac.',[TE,LI],['cubes-pastel']),
('sweet-choco','Sweet tin · Chocolate','sweet','Sweet tin','Chocolate lovers, this one is yours.','A chocolate bar, a waffle heart, tiny biscuits and a few pastel treats scattered over creamy white wax in a matte black tin.',[CH,LI,OR,BK],['dessert-choco']),
('tree','Bubble tree','winter','Figure','A forest of one.','A Christmas tree built from wax bubbles of every size, finished with a little star.',[WH],['tree-white']),
('hearts','Hearts in a boat','vessels','Set','Love, set afloat.','Three red textured hearts resting in a marble-effect boat.',[RD,BK,WH],['hearts-boat']),
('mandarins','Mandarins','winter','Figure','Christmas in a peel.','Whole and half-peeled mandarins in bright orange — one open to show its segments.',[OR],['mandarins']),
('pillar','Bubble pillar','shapes','Shape','Hundreds of tiny bubbles.','A pillar wrapped in rows of small wax bubbles. In white and coral.',[WH,CO],['pillar-tray','pillars-trio']),
('gingerbread','Gingerbread','winter','Figure','Freshly baked, never eaten.','A smiling gingerbread man with a bow tie and buttons.',[CH],['gingerbread']),
('basketball','Basketball','shapes','Shape','Game on.','A bright orange basketball, seams and all. For players, fans and anyone who likes things a little different.',[OR],['basketball']),
('snowflake','Snowflake','winter','Shape','No two alike.','Fine leafy arms and a ridged edge, sculpted like a frosted snowflake. In lilac and white, some with a blush of pink.',[LI,WH,BLUSH],['snowflake-lilac','snow-set-glow','snow-set-grey']),
('melting','Melting snowman','winter','Figure','Had enough of winter.','A snowman with a carrot nose and coal buttons, melting into a puddle.',[WH,OR],['snowman-melting']),
('winter-set','Lilac winter set','winter','Set','The whole family.','A snowman, a bubble tree, a mitten, a bubble pillar and a snowflake — all in one soft lilac shade.',[LI],['lilac-group']),
]
# catalogue order: one colour story, deep violet -> pale lilac -> cream & white -> grey -> black
ORDER = ['hearts','stone-bowl','shell','snowflake','cubes','mittens','bell','winter-set',
         'snowman','melting','tree','mandarins','gingerbread',
         'sweet-duo','sweet-lilac','pillar','origami','sweet-choco','basketball']
assert sorted(ORDER) == sorted(r[0] for r in C)
C.sort(key=lambda r: ORDER.index(r[0]))
