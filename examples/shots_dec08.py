import json
W="Art style from the reference image only: pastel cartoon illustration, clean dark outlines, soft aqua, pink and orange palette, textured coloured-pencil shading. Subject: {s} Vertical 9:16, a single full-bleed image, not a collage; one continuous scene filling the frame edge to edge, no inset panels, frames or borders. Main subject centred in the middle band (25% to 72% of the height), fully visible. No text, no letters, no words, no numbers, no logos."
AF="a deep-sea anglerfish (round dark grey-brown body, huge wide mouth full of long thin needle teeth, tiny eyes, small fins, one thin flexible rod growing from the top of its forehead with a softly glowing aqua bulb on the tip)"
GG="the Golden Gate Bridge (art-deco suspension bridge with two tall stepped towers and long draping main cables over San Francisco Bay)"
TP="the Leaning Tower of Pisa (cylindrical white-marble bell tower with stacked rows of round arches and columns, eight levels, small belfry on top)"
S={}
S['angler']=[
[0,"ang_0",f"{AF} wearing tiny orange sunglasses and grinning, its glowing lure is a little glowing lamp bulb, sipping a pink drink with a straw, swimming straight toward the viewer, while two tiny wide-eyed silver fish stare at it in shock. Background: deep dark teal-navy ocean water with drifting glowing specks","GLOWING LAMP?"],
[1,"ang_1",f"{AF} swimming in the deep ocean; far above at the very top of the frame faint sunlight rays fade out into darkness, below it everything gets darker. Background: gradient of pale aqua water at the top fading to deep navy",None],
[2,"ang_2",f"{AF} hovering alone over a bare dark sandy seabed looking around hungrily, with nothing else around it, empty pitch-black water. Background: deep navy-black water with a few faint specks, dark seabed",None],
[3,"ang_3",f"side view close-up of a female {AF}, clearly showing the long thin fishing-rod stalk growing out of the top of her forehead and bending forward, with the glowing aqua bulb lure dangling at its end in front of her mouth. Background: deep navy ocean water",None],
[4,"ang_4","a close-up of an anglerfish's glowing round lure bulb at the end of its thin rod, drawn with a cut-away window showing many tiny cute glowing aqua bacteria dots swirling inside the bulb, the anglerfish's toothy face blurred just below. Background: deep navy ocean",None],
[5,"ang_5",f"a small school of five little silver fish swimming curiously toward the glowing lure of {AF}, the anglerfish's huge open toothy mouth waiting just below the lure in the dark. Background: pitch-dark deep navy ocean, the lure is the only light",None],
[6,"ang_6",f"{AF} snapping its huge toothy jaws shut on a small silver fish, with cartoon motion lines and a little splash of bubbles. Background: dark purple-navy deep ocean","SNAP."],
[7,"ang_7",f"{AF} with a hugely stretched round balloon-like belly after swallowing a fish twice its own size; the big fish's tail is still sticking out of the anglerfish's mouth. Background: dark teal deep ocean with bubbles",None],
[8,"ang_8",f"a big female {AF} side by side with a tiny plain male anglerfish about one tenth of her size that has no rod and no lure on its head; the tiny male looks up at her. Background: deep navy ocean with faint specks",None],
[9,"ang_9",f"a tiny plain male anglerfish (no lure) biting onto the belly of a big female {AF} and holding on tight with its little jaws. Background: deep indigo ocean water",None],
[10,"ang_10",f"the underside of a big female {AF} with a tiny male anglerfish fused into her belly skin, half merged into her body, with soft pink blood-vessel lines running between them. Background: deep navy ocean",None],
[11,"ang_11",f"a big female {AF} with exactly six tiny male anglerfish attached and fused along her belly, hanging below her like little ornaments. Background: dark teal-navy ocean with glowing specks","SIX MALES."],
[12,"ang_12","a smartphone floating in the dark deep sea, its screen glowing brightly with a stylish colourful streetwear fashion store homepage (model in a hoodie, product cards), while around it many dim grey phones show identical dull grey store pages. Background: deep navy ocean, the bright phone is the only light",None]]
S['goldgate']=[
[0,"gg_0",f"{GG} painted in bold black and yellow bumblebee stripes, with a giant cute cartoon bumblebee wearing orange sunglasses sitting on top of one tower, sipping a drink. Background: pastel blue bay and pink sky","LIKE A BUMBLEBEE?"],
[1,"gg_1",f"a grey 1930s US Navy warship sailing through thick white fog toward {GG} whose towers are painted in black and yellow stripes, clearly visible in the fog. Background: foggy pale aqua bay",None],
[2,"gg_2",f"{GG} painted in red and white candy-cane stripes, with a small 1930s army biplane flying overhead. Background: pastel blue sky and bay",None],
[3,"gg_3","1930s construction workers in flat caps on a half-built steel bridge tower high above a bay, painting the steel beams with brushes in a reddish-orange primer, the bare steel gets red-orange as they paint. Background: pastel bay and sky",None],
[4,"gg_4","a cartoon 1930s architect in a brown suit and round glasses standing on the shore, looking up in awe at a half-built red-orange bridge tower, little pink hearts floating above his head. Background: pastel San Francisco bay with hills",None],
[5,"gg_5","a cartoon 1930s architect in a brown suit and round glasses holding up a bright orange paint swatch card proudly in one hand, while tossing aside a grey swatch card and a black swatch card with the other hand. Background: drafting table in a sunny studio with bridge sketches",None],
[6,f"gg_6",f"{GG} painted bright orange, stretching between rolling golden-brown hills, contrasting against a deep blue sea and blue sky. Background: pastel golden hills and blue bay",None],
[7,"gg_7",f"a small cargo ship sailing through thick white fog, with the bright orange towers of {GG} rising clearly out of the fog ahead. Background: misty white fog over the bay",None],
[8,"gg_8",f"a cartoon 1930s architect in a brown suit and round glasses cheering with a big paint bucket of bright orange paint, standing in front of the finished bright orange {GG}. Background: pastel blue bay and sky","INTERNATIONAL ORANGE"],
[9,"gg_9",f"opening day of the new bright orange {GG} in 1937: crowds of happy cartoon people in 1930s clothes walking across the bridge deck with flags and balloons. Background: sunny pastel bay",None],
[10,"gg_10",f"bridge painters in white overalls and safety harnesses hanging on the main cable of the bright orange {GG}, rolling fresh orange paint onto the steel. Background: blue sky and bay far below",None],
[11,"gg_11",f"a high aerial view of a narrow strait of blue water connecting a bay to the open Pacific Ocean between two green headlands, with the bright orange {GG} spanning across the strait, a small sailboat passing through. Background: pastel ocean and land","NOT GOLDEN."],
[12,"gg_12","a laid-back cartoon woman in orange sunglasses on a waterfront bench holding up a smartphone whose screen shows a bold, stylish orange-accented fashion store homepage with product cards, beside her a laptop showing a plain dull grey store page. Background: the bright orange Golden Gate Bridge in the distance over the bay",None]]
S['pisa']=[
[0,"pis_0",f"{TP} leaning over dramatically, and a laid-back cartoon guy in orange sunglasses and a pink shirt casually holding it up with one hand while sipping an iced drink with the other, a pigeon on his head. Background: pastel blue sky over green lawn","800 YEARS."],
[1,"pis_1","medieval stonemasons in tunics building the first round arcaded storey of a white-marble bell tower beside a white marble cathedral, blocks of marble and wooden cranes around. Background: green lawn and pastel Italian sky",None],
[2,"pis_2","a cut-away cross-section view of an unfinished three-storey white-marble round bell tower starting to tilt to one side, its shallow foundation sitting in soft, wet, squishy brown clay soil drawn below ground. Background: green lawn above ground, layers of soil below",None],
[3,"pis_3","medieval soldiers with spears and red-and-white banners marching away past an abandoned, unfinished, slightly tilted white-marble round bell tower with empty wooden scaffolding and weeds growing at its base. Background: pastel Tuscan countryside",None],
[4,"pis_4","medieval builders on wooden scaffolding adding new upper storeys to a tilted white-marble round bell tower, deliberately stacking the stones higher on the low side so the new floors bend back toward upright; one builder points at the difference with a measuring rod. Background: pastel Italian sky",None],
[5,"pis_5",f"{TP} drawn with a visible gentle banana-shaped curve as well as its lean, the upper part bending back toward vertical, a small cartoon tourist tracing the curve in the air with a finger. Background: sunny pastel square with green lawn","IT CURVES."],
[6,"pis_6",f"{TP} leaning heavily, its entrance gate locked shut with a barrier fence and striped tape across it, disappointed cartoon tourists outside the fence. Background: grey-blue cloudy sky and green lawn",None],
[7,"pis_7","engineers in hard hats inside a tunnel under the foundation of a leaning white-marble tower, using a long drill to pull out small amounts of brown soil, little buckets of soil beside them. Cross-section view showing the tower base above the tunnel. Background: layers of earth",None],
[8,"pis_8",f"{TP} slowly moving back slightly toward upright, with a faint dotted ghost outline of its old, more-leaning position behind it and a small curved arrow showing the movement. Background: pastel blue sky and green lawn",None],
[9,"pis_9",f"a team of cartoon engineers in hard hats putting down their tools and standing back to admire {TP}, which still clearly leans. Background: sunny pastel square","NEVER STRAIGHT."],
[10,"pis_10",f"a long happy queue of cartoon tourists with cameras and sunhats waiting to climb {TP}, which still clearly leans, a few tourists waving from the top balcony. Background: bright pastel summer sky and green lawn",None],
[11,"pis_11","a laid-back cartoon shop owner in orange sunglasses at a café table, using a laptop whose screen shows an online store homepage with a glowing new 3D hero banner section sliding into place on the existing page. Background: sunny Italian piazza with the Leaning Tower of Pisa in the distance",None]]
sh=json.load(open('/home/claude/reels2/shots.json'))
req=[]
for v,L in S.items():
    sh[v]=[[a,b,c,d] for a,b,c,d in L]
    for a,b,c,d in L: req.append({'name':b,'prompt':W.format(s=c)})
json.dump(sh,open('/home/claude/reels2/shots.json','w'))
json.dump(req,open('/home/claude/reels2/wk/req.json','w'))
print(len(req))
