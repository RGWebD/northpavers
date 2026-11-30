# name, short description (alt), tags. Dropped: g20/g21/g22 (exact duplicates of g05/g06/g07), f06 (machine dominated by its maker's branding), f08 (person's face clearly visible)
P=[
('g01','New paver pool deck around a freshly built pool, covered lanai behind',['pool']),
('g02','Curving gray paver walkway leading to the front door of a new farmhouse-style home',['walk']),
('g03','Round stone-capped fire pit set in a river-rock bed beside a new paver patio',['fire']),
('g04','Paver pool deck in a blend of grays laid around a pool under construction',['pool']),
('g05','Paver pool deck and tiled spa behind a home with a covered porch',['pool']),
('g06','Light travertine-look porch pavers running the length of a covered lanai',['patio']),
('g07','Herringbone brick-paver walkway with brick-capped planter borders',['walk']),
('g08','Straight paver walkway crossing a lawn to a gravel border',['walk']),
('g09','Curving paver walkway through a newly cleared wooded yard',['walk']),
('g10','Curved paver patio wrapping the back of a home',['patio']),
('g11','Paver patio under a covered porch with a ceiling fan',['patio']),
('g12','Paver patio with wraparound steps at a back porch',['patio']),
('g13','Old-brick herringbone patio with a brick seat wall at a front porch',['walk','patio']),
('g14','Crew setting a flagstone rock waterfall at the edge of a pool shell',['pool','stone']),
('g15','Travertine pool deck around a free-form pool under live oaks',['pool']),
('g16','Raised spa with dark stone veneer and a paver pool deck',['pool','stone']),
('g17','Wide paver walkway leading up to a white two-story home',['walk']),
('g18','Raised round spa with blue tile and a paver deck',['pool']),
('g19','Paver deck laid around a pool shell before plastering',['pool']),
('g23','Square paver fire-pit pad joined to a long paver walkway at golden hour',['fire','walk']),
('f01','Sunlit travertine pool deck around a free-form pool',['pool']),
('f02','Free-form pool with a rock waterfall and travertine deck',['pool','stone']),
('f03','Free-form pool with travertine French-pattern deck and rock waterfall',['pool','stone']),
('f04','Travertine deck curving around a pool and rock waterfall',['pool','stone']),
('f05','Stone-filled gabion wall baskets on a job site',['stone']),
('f07','Stone fire pit set into a travertine patio near a pavilion',['fire','patio']),
('f09','Multi-tone paver patio along a stucco home and screen room',['patio']),
('f10','Paver patio outside a screen room, white vinyl fence',['patio']),
]
DESC={n:d for n,d,_ in P}
TAGS={n:t for n,_,t in P}
# fractional blur boxes (x0,y0,x1,y1)
BLUR={
 'g03':[(.32,.2,.42,.29)],          # worker's head (profile)
 'g09':[(.705,.425,.765,.475)],     # distant person's head
 'f03':[(.17,.41,.26,.48)],         # truck door logo
}

# crops (fractional x0,y0,x1,y1) applied before export
CROP={'g14':(0,.27,1,1)}  # removes the roll-off container lettering/phone numbers above the waterfall
