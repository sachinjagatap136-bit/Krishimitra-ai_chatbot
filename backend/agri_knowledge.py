"""Curated Indian agricultural knowledge base for crops, diseases, soil, fertilizers, KVKs, and MSP benchmarks."""

from __future__ import annotations

SUPPORTED_CROPS = [
    "Sweet Potato",
    "Tomato",
    "Potato",
    "Rice",
    "Wheat",
    "Cotton",
    "Onion",
    "Chilli",
    "Maize",
    "Banana",
    "Sugarcane",
    "Groundnut",
    "Soybean",
    "Mustard",
    "Chickpea (Chana)",
    "Tur (Pigeon Pea)",
    "Turmeric",
    "Ragi (Finger Millet)",
]

# Disease library keyed by crop -> list of common Indian crop diseases
DISEASE_LIBRARY: dict[str, list[dict]] = {
    "Sweet Potato": [
        {
            "name": "Sweet Potato Feathery Mottle / Leaf Curl Viral Complex",
            "simple_explanation": "A viral infection spread mainly by tiny insects (aphids and whiteflies) or infected vine cuttings, causing mottled patterns, puckering, and stunted vines.",
            "causes": [
                "Planting vine cuttings taken from infected mother plants",
                "Sap-sucking aphids and whiteflies carrying virus from nearby weeds",
            ],
            "symptoms": [
                "Yellowish feather-like or ring patterns along leaf veins",
                "Leaf curling, crinkling, and smaller new leaves",
                "Reduced tuber size at harvest",
            ],
            "visual_tags": ["yellow", "curl", "mottle", "mosaic"],
            "organic_treatment": [
                "Uproot and destroy severely infected vines early so insects cannot spread the virus",
                "Spray Neem oil (3–5 ml per litre of water) every 7–10 days to control aphids and whiteflies",
                "Install yellow sticky traps (8–10 per acre) to catch flying vectors",
            ],
            "chemical_treatment": [
                "Control insect vectors if infestation is severe using Imidacloprid 17.8% SL (0.3 ml/litre) as advised by local KVK",
                "Note: Chemical sprays cannot cure an existing virus in a plant; focus on stopping spread to healthy vines",
            ],
            "prevention": [
                "Always select healthy, certified virus-free vine cuttings",
                "Keep field bunds free of morning glory weeds that harbor viruses",
                "Avoid reusing cuttings from stunted plants",
            ],
        },
        {
            "name": "Sweet Potato Leaf Spot / Alternaria Blight",
            "simple_explanation": "A fungal disease common during warm humid weather that creates dark brown spots with concentric rings on older leaves.",
            "causes": [
                "Alternaria fungus surviving on old crop residue in soil",
                "High humidity, morning dew, and overhead watering wetting leaves",
            ],
            "symptoms": [
                "Dark brown circular spots with target-like rings on leaves",
                "Yellow halo around brown spots",
                "Leaves drying and dropping early in severe cases",
            ],
            "visual_tags": ["brown", "dark_spot", "ring", "blight"],
            "organic_treatment": [
                "Remove heavily spotted lower leaves to improve airflow",
                "Spray Trichoderma viride or Pseudomonas fluorescens (5 g/litre) preventively",
                "Avoid wetting foliage in the evening",
            ],
            "chemical_treatment": [
                "Spray Mancozeb 75% WP (2.5 g/litre) or Copper Oxychloride (3 g/litre) at 10-day intervals if spreading rapidly",
            ],
            "prevention": [
                "Practice 2–3 year crop rotation with legumes or cereals",
                "Plant on raised ridges for good drainage",
                "Clear old vines after harvest",
            ],
        },
        {
            "name": "Sweet Potato Weevil & Tuber Rot Risk",
            "simple_explanation": "Damage caused by sweet potato weevil larvae boring into tubers and secondary fungal rot when soil cracks open.",
            "causes": [
                "Dry soil cracking that lets weevils reach underground tubers",
                "Infected planting slips or continuous sweet potato cultivation",
            ],
            "symptoms": [
                "Yellowing and wilting of vines near the base",
                "Small holes and dark bitter tunnels inside tubers",
            ],
            "visual_tags": ["wilt", "hole", "rot"],
            "organic_treatment": [
                "Earth up soil around the base of vines to seal soil cracks",
                "Use sweet potato weevil pheromone traps (1 trap per 100 sq.m)",
                "Dip vine cuttings in Beauveria bassiana or neem solution before planting",
            ],
            "chemical_treatment": [
                "Follow KVK-recommended soil drenching only in severe hotspot fields; harvest promptly at maturity",
            ],
            "prevention": [
                "Dip healthy vine cuttings before planting",
                "Maintain even soil moisture so cracks do not form",
                "Harvest on time; delayed harvesting increases weevil damage",
            ],
        },
    ],
    "Tomato": [
        {
            "name": "Tomato Early Blight (Alternaria solani)",
            "simple_explanation": "A very common fungal infection starting on older lower leaves, forming dark brown 'bull's-eye' rings.",
            "causes": [
                "Warm temperatures (24–29°C) with frequent rain or heavy dew",
                "Fungus splashing from soil onto lower leaves",
            ],
            "symptoms": [
                "Dark brown spots with concentric rings on older lower leaves",
                "Yellowing around spots causing leaves to dry up",
                "Dark sunken spots near fruit stem",
            ],
            "visual_tags": ["brown", "dark_spot", "yellow"],
            "organic_treatment": [
                "Prune lowest leaves touching the soil and mulch with dry straw",
                "Spray Copper-based bio-fungicide or Trichoderma + Pseudomonas mix (5 g/litre)",
                "Water at the root zone (drip/furrow) rather than splashing leaves",
            ],
            "chemical_treatment": [
                "Spray Mancozeb 75% WP (2.5 g/litre) or Azoxystrobin + Difenoconazole as per local agri-officer label",
            ],
            "prevention": [
                "Stake tomato plants so leaves stay off wet soil",
                "Use mulching to block soil splash",
                "Rotate tomato with non-solanaceous crops like maize or pulses",
            ],
        },
        {
            "name": "Tomato Leaf Curl Virus (ToLCV)",
            "simple_explanation": "A serious viral disease spread by whiteflies that causes upward cupping of leaves and poor fruiting.",
            "causes": [
                "Whitefly insects feeding on tender leaves and transmitting the virus",
                "Hot dry weather favoring rapid whitefly breeding",
            ],
            "symptoms": [
                "Leaves curl upward or downward and look thick/leathery",
                "Yellowing of leaf margins and stunted bushy plant growth",
                "Flowers drop without setting fruit",
            ],
            "visual_tags": ["yellow", "curl", "stunted"],
            "organic_treatment": [
                "Remove infected plants early in the first 30 days to protect the rest of the crop",
                "Spray Neem oil 1500 ppm (3–5 ml/litre) + soap sticker on leaf undersides",
                "Hang 10–12 yellow sticky traps per acre",
            ],
            "chemical_treatment": [
                "Control whitefly early using Thiamethoxam 25% WG (0.3 g/litre) or Diafenthiuron as recommended by KVK",
            ],
            "prevention": [
                "Grow ToLCV-tolerant hybrids (e.g., Arka Rakshak, Arka Samrat)",
                "Raise seedlings under 40-mesh insect-proof nylon net",
                "Plant 2 rows of marigold or maize as barrier crop",
            ],
        },
        {
            "name": "Tomato Late Blight",
            "simple_explanation": "A fast-spreading water-mold disease during cool, cloudy, rainy weather that causes dark water-soaked patches.",
            "causes": [
                "Cool, misty, rainy weather (15–22°C) with high humidity >85%",
                "Phytophthora infestans spores carried by wind and rain",
            ],
            "symptoms": [
                "Irregular greenish-black water-soaked patches on leaves and stems",
                "White cottony growth on leaf undersides in humid mornings",
                "Firm brown rot on green or ripe fruits",
            ],
            "visual_tags": ["black", "white_mold", "water_soaked", "brown"],
            "organic_treatment": [
                "Immediately remove and bury infected leaves/fruits away from the field",
                "Improve air circulation by staking and wider spacing",
                "Apply preventive Copper Oxychloride (2.5–3 g/litre) before rains",
            ],
            "chemical_treatment": [
                "In high-risk weather, apply Metalaxyl + Mancozeb (2 g/litre) or Cymoxanil + Mancozeb immediately after consulting KVK",
            ],
            "prevention": [
                "Avoid planting near potato fields",
                "Do not irrigate during cloudy evenings",
                "Scout daily when continuous rain is forecast",
            ],
        },
    ],
    "Potato": [
        {
            "name": "Potato Late Blight",
            "simple_explanation": "The most destructive potato disease in cool damp weather, rapidly blackening leaves and rotting tubers.",
            "causes": [
                "Phytophthora infestans thriving in cool (12–20°C), foggy, or rainy conditions",
                "Infected seed tubers planted without sorting",
            ],
            "symptoms": [
                "Dark brown-black water-soaked blotches at leaf tips and edges",
                "White downy ring on underside of leaves",
                "Rotting smell in severely affected fields",
            ],
            "visual_tags": ["black", "brown", "white_mold"],
            "organic_treatment": [
                "Earth up ridges properly so spores cannot wash down onto tubers",
                "Spray preventive Copper Oxychloride (3 g/litre) when fog/rain starts",
            ],
            "chemical_treatment": [
                "Spray Mancozeb (2.5 g/litre) preventively or Cymoxanil + Mancozeb / Dimethomorph at first sign per ICAR-CPRI advisory",
            ],
            "prevention": [
                "Use disease-free certified seed tubers (e.g., Kufri Jyoti, Kufri Bahar)",
                "Destroy cull piles of leftover potatoes near fields",
            ],
        },
        {
            "name": "Potato Early Blight",
            "simple_explanation": "A fungal leaf spot disease occurring during warm weather or when plants lack nitrogen/potash.",
            "causes": [
                "Nutrient stress (low nitrogen/potassium) weakening older leaves",
                "Alternaria fungus surviving in soil debris",
            ],
            "symptoms": [
                "Small dark brown spots with concentric rings on older leaves",
                "Yellowing between spots",
            ],
            "visual_tags": ["brown", "yellow", "dark_spot"],
            "organic_treatment": [
                "Apply balanced vermicompost + potash so plants stay vigorous",
                "Spray Trichoderma harzianum or neem-based bio-fungicide",
            ],
            "chemical_treatment": [
                "Spray Mancozeb 75% WP (2 g/litre) or Chlorothalonil if >5% foliage is affected",
            ],
            "prevention": [
                "Ensure balanced fertilizer application",
                "Irrigate adequately without drought stress",
            ],
        },
    ],
    "Rice": [
        {
            "name": "Rice Blast (Leaf & Neck Blast)",
            "simple_explanation": "A fungal disease creating diamond-shaped grey-white spots on rice leaves; if it hits the panicle neck, grains turn empty.",
            "causes": [
                "Excess urea (nitrogen) fertilizer making leaves overly lush and soft",
                "Cool nights, heavy dew, and prolonged leaf wetness",
            ],
            "symptoms": [
                "Spindle/diamond-shaped spots with grey center and dark brown border",
                "Drying of leaves looking like burn patches from afar",
                "Blackening at panicle neck causing white empty chaffy panicles",
            ],
            "visual_tags": ["brown", "grey", "white", "diamond"],
            "organic_treatment": [
                "Stop excess Urea top-dressing immediately; apply balanced Potash",
                "Spray Pseudomonas fluorescens (10 g/litre) as preventive bio-control",
            ],
            "chemical_treatment": [
                "Spray Tricyclazole 75% WP (0.6 g/litre) or Isoprothiolane as per KVK/agri-department guidance",
            ],
            "prevention": [
                "Treat seeds with Pseudomonas or Carbendazim before sowing",
                "Avoid excess nitrogen; split Urea into 3 doses",
                "Grow blast-tolerant varieties suited to your district",
            ],
        },
        {
            "name": "Rice Brown Spot",
            "simple_explanation": "A fungal disease strongly linked to poor or nutrient-deficient soil (low potash/zinc/organic matter).",
            "causes": [
                "Soil nutrient deficiency (especially potassium, zinc, silicon)",
                "Water stress or salinity stress",
            ],
            "symptoms": [
                "Many small oval sesame-seed-like brown spots on leaves",
                "Yellow halo around spots and discolored grains",
            ],
            "visual_tags": ["brown", "yellow", "dark_spot"],
            "organic_treatment": [
                "Improve soil health with FYM/compost and green manure",
                "Correct Zinc deficiency with Zinc Sulphate (if soil test shows low Zn)",
            ],
            "chemical_treatment": [
                "Spray Propiconazole (1 ml/litre) or Mancozeb (2.5 g/litre) if severe",
            ],
            "prevention": [
                "Use healthy seeds and hot-water/bio-agent seed treatment",
                "Apply balanced NPK + micronutrients",
            ],
        },
        {
            "name": "Rice Bacterial Leaf Blight (BLB)",
            "simple_explanation": "A bacterial infection causing yellow-white wavy stripes starting from leaf tips and drying downward.",
            "causes": [
                "High wind and rain causing tiny leaf wounds where bacteria enter",
                "High nitrogen fertilizer and stagnant deep water",
            ],
            "symptoms": [
                "Water-soaked yellow stripes along leaf edges turning straw-white",
                "Milky bacterial ooze drops on morning leaves",
            ],
            "visual_tags": ["yellow", "white", "stripe"],
            "organic_treatment": [
                "Drain excess standing water from the paddy field for 3–4 days",
                "Skip nitrogen top-dressing until symptoms stop",
                "Spray fresh cow dung extract (20 g/litre strained) or Pseudomonas spray",
            ],
            "chemical_treatment": [
                "Consult KVK before spraying Copper Oxychloride (2.5 g/litre); antibiotics should only be used if officially advised",
            ],
            "prevention": [
                "Avoid clipping seedling leaf tips before transplanting",
                "Keep field bunds clean and avoid water flowing from infected upstream fields",
            ],
        },
    ],
    "Wheat": [
        {
            "name": "Wheat Yellow / Brown Rust",
            "simple_explanation": "A wind-borne fungal disease producing bright yellow or orange-brown powder stripes on wheat leaves.",
            "causes": [
                "Cool humid winter mornings (10–20°C) with dew",
                "Susceptible wheat varieties",
            ],
            "symptoms": [
                "Powdery yellow-orange pustules arranged in stripes along leaf veins",
                "Yellow/orange powder rubs off onto fingers when touched",
            ],
            "visual_tags": ["orange", "yellow", "rust", "powder"],
            "organic_treatment": [
                "Avoid excessive irrigation during cool cloudy periods",
                "Monitor north/west field borders early in January–February",
            ],
            "chemical_treatment": [
                "Spray Propiconazole 25% EC (1 ml/litre) or Tebuconazole at first appearance per ICAR-IIWBR advisory",
            ],
            "prevention": [
                "Sow rust-resistant wheat varieties (e.g., HD-2967, HD-3086, DBW-187)",
                "Sow on recommended dates to escape peak rust weather",
            ],
        },
        {
            "name": "Wheat Powdery Mildew",
            "simple_explanation": "White flour-like fungal powder coating upper leaf surfaces in cool shaded or dense crops.",
            "causes": [
                "High humidity, dense sowing, and excessive nitrogen",
            ],
            "symptoms": [
                "White powdery patches on leaves and leaf sheaths turning grey-brown later",
            ],
            "visual_tags": ["white", "powder", "white_mold"],
            "organic_treatment": [
                "Spray wettable Sulphur (2 g/litre) or potassium bicarbonate solution",
            ],
            "chemical_treatment": [
                "Spray Propiconazole (1 ml/litre) if upper flag leaves are getting covered",
            ],
            "prevention": [
                "Avoid overly dense seed rate and excess nitrogen",
            ],
        },
    ],
}

# Fallback generic disease templates for other crops (Cotton, Onion, Chilli, Maize, Banana)
GENERIC_CROP_DISEASES: dict[str, list[dict]] = {
    "Cotton": [
        {
            "name": "Cotton Leaf Curl / Sucking Pest Stress",
            "simple_explanation": "Upward curling and vein thickening caused by whiteflies/jassids or viral stress.",
            "causes": ["Whiteflies and jassids feeding on tender leaves", "Dry hot spells"],
            "symptoms": ["Leaf margin curling upward or downward", "Yellowing/reddening of leaves"],
            "visual_tags": ["yellow", "curl", "red"],
            "organic_treatment": ["Spray Neem oil (5 ml/litre)", "Use yellow sticky traps (10/acre)"],
            "chemical_treatment": ["Consult KVK for Flonicamid or Acetamiprid only if pest crosses threshold"],
            "prevention": ["Grow tolerant Bt/Desi hybrids and avoid excess urea"],
        },
        {
            "name": "Cotton Alternaria Leaf Spot",
            "simple_explanation": "Brown circular spots with concentric rings on leaves during humid weather.",
            "causes": ["High humidity and nutrient stress"],
            "symptoms": ["Brown circular lesions with yellow halo"],
            "visual_tags": ["brown", "dark_spot"],
            "organic_treatment": ["Apply potash nutrition and remove heavily infected lower leaves"],
            "chemical_treatment": ["Spray Mancozeb (2.5 g/litre) or Copper Oxychloride if spreading"],
            "prevention": ["Crop rotation and balanced fertilization"],
        },
    ],
    "Onion": [
        {
            "name": "Onion Purple Blotch",
            "simple_explanation": "Fungal disease causing purplish-brown sunken spots on onion leaves, reducing bulb size.",
            "causes": ["High humidity, rain, and thrips damage creating entry points"],
            "symptoms": ["Small white sunken dots turning into purple-brown oval patches"],
            "visual_tags": ["brown", "purple", "white"],
            "organic_treatment": ["Control thrips with Neem oil (3 ml/litre)", "Ensure well-drained raised beds"],
            "chemical_treatment": ["Spray Mancozeb (2.5 g/litre) + sticker or Tebuconazole per KVK advice"],
            "prevention": ["Avoid overhead sprinkler irrigation during humid evenings"],
        },
    ],
    "Chilli": [
        {
            "name": "Chilli Leaf Curl (Murda Complex)",
            "simple_explanation": "Curling and crinkling of chilli leaves caused by thrips, mites, or virus.",
            "causes": ["Thrips causing upward boat-shaped curl; mites causing downward curl"],
            "symptoms": ["Narrow, crinkled, curled leaves and flower drop"],
            "visual_tags": ["curl", "yellow"],
            "organic_treatment": ["Spray Neem oil + Panchagavya or Verticillium lecanii", "Install blue & yellow sticky traps"],
            "chemical_treatment": ["Rotate Fipronil (for thrips) or Spiromesifen (for mites) after KVK check"],
            "prevention": ["Border crop of maize/sorghum and healthy nursery seedlings"],
        },
        {
            "name": "Chilli Anthracnose / Die-Back",
            "simple_explanation": "Dark sunken spots on ripening chillies and drying of branch tips.",
            "causes": ["Colletotrichum fungus spreading in rain splashes"],
            "symptoms": ["Sunken black-brown circular lesions on chilli pods", "Drying twigs from tip down"],
            "visual_tags": ["black", "brown", "dark_spot"],
            "organic_treatment": ["Pick and destroy rotting fruits; spray Trichoderma/Pseudomonas"],
            "chemical_treatment": ["Spray Azoxystrobin or Mancozeb as recommended by local agri officer"],
            "prevention": ["Treat seeds before sowing and maintain proper plant spacing"],
        },
    ],
    "Maize": [
        {
            "name": "Turcicum Leaf Blight",
            "simple_explanation": "Long cigar-shaped grey-green or tan lesions on maize leaves.",
            "causes": ["Moderate temperatures and high humidity"],
            "symptoms": ["Long boat/cigar-shaped grey-brown lesions on lower leaves moving upward"],
            "visual_tags": ["brown", "grey"],
            "organic_treatment": ["Remove severely blighted bottom leaves and maintain field hygiene"],
            "chemical_treatment": ["Spray Mancozeb (2.5 g/litre) at early tassel stage if severe"],
            "prevention": ["Use resistant hybrids and rotate with pulses"],
        },
    ],
    "Banana": [
        {
            "name": "Banana Sigatoka Leaf Spot",
            "simple_explanation": "Yellow streaks turning into dark brown/black dead streaks on banana leaves.",
            "causes": ["Warm wet weather and poor drainage/spacing"],
            "symptoms": ["Yellow-brown streaks parallel to leaf veins coalescing into dead margins"],
            "visual_tags": ["yellow", "brown", "black"],
            "organic_treatment": ["De-leafing (cut off heavily infected old leaves) and clear drainage channels"],
            "chemical_treatment": ["Spray Propiconazole (1 ml/litre) + mineral oil/sticker per ICAR-NRCB advice"],
            "prevention": ["Maintain spacing and potassium nutrition"],
        },
    ],
    "Sugarcane": [
        {
            "name": "Sugarcane Red Rot",
            "simple_explanation": "A serious fungal disease rotting the inside of the cane red with white cross-bands and a sour alcoholic smell.",
            "causes": ["Planting infected seed setts", "Stagnant water moving spores across rows"],
            "symptoms": ["Third/fourth leaf from top yellowing and drying", "Reddish internal pith with white patches when stalk is split"],
            "visual_tags": ["red", "yellow", "wilt"],
            "organic_treatment": ["Uproot and burn infected clumps immediately", "Treat healthy setts with Trichoderma viride slurry before planting"],
            "chemical_treatment": ["Dip seed setts in Carbendazim 0.1% solution before planting; do not ratoon an infected crop"],
            "prevention": ["Use certified disease-free setts from healthy nurseries and rotate with paddy/pulses"],
        },
    ],
    "Groundnut": [
        {
            "name": "Groundnut Tikka Leaf Spot (Early & Late)",
            "simple_explanation": "Dark brown-black circular spots with yellow halos on groundnut leaves causing early leaf fall.",
            "causes": ["Humid monsoon weather and fungus surviving on crop debris"],
            "symptoms": ["Circular dark brown spots on upper/lower leaf surface", "Leaves turning yellow and dropping before pod filling"],
            "visual_tags": ["brown", "black", "yellow", "dark_spot"],
            "organic_treatment": ["Spray Neem seed kernel extract (5%) or Trichoderma bio-fungicide preventively", "Intercrop with Bajra/Tur"],
            "chemical_treatment": ["Spray Mancozeb (2.5 g/litre) or Carbendazim + Mancozeb at 35–45 days if spots spread"],
            "prevention": ["Deep summer ploughing and 2-year crop rotation with cereals"],
        },
    ],
    "Soybean": [
        {
            "name": "Soybean Yellow Mosaic / Rust",
            "simple_explanation": "Bright yellow mosaic mottling spread by whiteflies or reddish-brown rust pustules on leaf undersides.",
            "causes": ["Whitefly vectors carrying Yellow Mosaic Virus", "High humidity triggering Phakopsora rust"],
            "symptoms": ["Bright yellow patches alternating with green leaf tissue", "Rusty brown powder on lower leaves"],
            "visual_tags": ["yellow", "orange", "rust", "brown"],
            "organic_treatment": ["Install 10 yellow sticky traps/acre and spray Neem oil (3–5 ml/litre) early", "Rogue out early mosaic plants"],
            "chemical_treatment": ["For rust, spray Hexaconazole (1 ml/litre) per ICAR-IISR guidance; for whitefly control consult KVK"],
            "prevention": ["Sow tolerant varieties like JS-95-60 / JS-20-34 / DSb-21"],
        },
    ],
    "Mustard": [
        {
            "name": "Mustard Alternaria Blight & White Rust",
            "simple_explanation": "Dark target-ring spots on leaves/pods or white blister-like pustules on leaf undersides.",
            "causes": ["Cool cloudy winter mornings with high humidity"],
            "symptoms": ["Concentric brown-black spots on leaves and siliquae", "Chalky white raised blisters beneath leaves"],
            "visual_tags": ["brown", "black", "white", "dark_spot"],
            "organic_treatment": ["Avoid excessive nitrogen and remove early infected lower leaves"],
            "chemical_treatment": ["Spray Mancozeb (2.5 g/litre) or Metalaxyl + Mancozeb at first white-rust sign per DRMR advisory"],
            "prevention": ["Timely October sowing and seed treatment with Trichoderma"],
        },
    ],
    "Chickpea (Chana)": [
        {
            "name": "Chickpea Fusarium Wilt",
            "simple_explanation": "Sudden drooping and drying of chickpea plants from the top while roots look black inside when split.",
            "causes": ["Soil-borne Fusarium fungus thriving in warm dry soil"],
            "symptoms": ["Drooping petioles and dull green/yellowing leaves", "Dark brown-black discoloration inside the main root"],
            "visual_tags": ["yellow", "wilt", "brown"],
            "organic_treatment": ["Apply Trichoderma-enriched FYM (2 kg Trichoderma in 100 kg compost) to soil before sowing"],
            "chemical_treatment": ["Chemical sprays do not cure wilt after infection; prevent via Carboxin + Thiram seed treatment"],
            "prevention": ["Grow wilt-resistant varieties like JG-11, JG-16, or Vijay and rotate with sorghum/wheat"],
        },
    ],
    "Tur (Pigeon Pea)": [
        {
            "name": "Tur Sterility Mosaic / Pod Borer Risk",
            "simple_explanation": "Bushy pale-green stunted plants with small leaves that fail to flower, or holes bored in green pods.",
            "causes": ["Eriophyid mites spreading Sterility Mosaic Virus", "Helicoverpa pod borer caterpillars during flowering"],
            "symptoms": ["Light green mosaic mottling and excessive branching without pods", "Round holes in pods with caterpillars"],
            "visual_tags": ["yellow", "mosaic", "stunted"],
            "organic_treatment": ["Install pheromone traps (5/acre) and bird perches for pod borer; spray Neem seed extract (5%) at 50% flowering"],
            "chemical_treatment": ["For severe pod borer, spray Emamectin Benzoate (0.4 g/litre) as per KVK threshold"],
            "prevention": ["Sow resistant varieties like ICP-8863 (Maruti), BSMR-736, or BRG-2"],
        },
    ],
    "Turmeric": [
        {
            "name": "Turmeric Leaf Blotch & Rhizome Rot",
            "simple_explanation": "Oval brown spots drying leaves early, or soft rotting of underground rhizomes in waterlogged beds.",
            "causes": ["Poor drainage during heavy monsoon", "Taphrina / Colletotrichum fungi"],
            "symptoms": ["Yellowish-brown blotches along leaf margins", "Yellowing of shoots and soft foul-smelling rhizomes"],
            "visual_tags": ["yellow", "brown", "rot"],
            "organic_treatment": ["Ensure raised-bed drainage and drench beds with Trichoderma + Pseudomonas culture"],
            "chemical_treatment": ["Drench root zone with Copper Oxychloride (3 g/litre) in waterlogged patches per IISR advice"],
            "prevention": ["Select healthy disease-free seed rhizomes and treat before planting"],
        },
    ],
    "Ragi (Finger Millet)": [
        {
            "name": "Ragi Finger & Neck Blast",
            "simple_explanation": "Diamond-shaped grey-brown spots on leaves and blackening at the finger neck causing chaffy grain.",
            "causes": ["Cloudy humid weather during ear emergence and excess nitrogen"],
            "symptoms": ["Spindle-shaped grey-center spots on leaves", "Blackened neck below earhead breaking off easily"],
            "visual_tags": ["brown", "grey", "black", "diamond"],
            "organic_treatment": ["Treat seeds with Pseudomonas fluorescens (10 g/kg) and avoid heavy Urea"],
            "chemical_treatment": ["Spray Tricyclazole 75% WP (0.6 g/litre) at 50% flowering if neck blast appears"],
            "prevention": ["Grow blast-tolerant varieties such as GPU-28, GPU-48, or ML-365"],
        },
    ],
}

# Salinity tolerance guide (ICAR / CSSRI reference classifications)
SALINITY_CROP_GUIDE = {
    "tolerant": [
        {"crop": "Barley", "max_ec": "8.0 dS/m", "note": "One of the best cereal crops for saline soils"},
        {"crop": "Cotton", "max_ec": "7.7 dS/m", "note": "Good tolerance once seedlings establish"},
        {"crop": "Sugarbeet / Beetroot", "max_ec": "7.0 dS/m", "note": "Tolerates moderate-to-high rootzone salt"},
        {"crop": "Mustard (Indian Mustard)", "max_ec": "6.0 dS/m", "note": "Strong Rabi oilseed choice for saline belts"},
        {"crop": "Wheat (Salt-tolerant varieties like KRL-210)", "max_ec": "6.0 dS/m", "note": "Choose CSSRI KRL series varieties"},
        {"crop": "Pearl Millet (Bajra) & Sorghum", "max_ec": "5.5–6.8 dS/m", "note": "Resilient Kharif dryland options"},
        {"crop": "Ragi (Finger Millet)", "max_ec": "4.5–5.5 dS/m", "note": "Hardy millet with moderate-to-good salt resilience"},
        {"crop": "Sugarcane (Tolerant varieties)", "max_ec": "4.0–5.0 dS/m", "note": "Establishes well with FYM + good drainage"},
    ],
    "moderately_tolerant": [
        {"crop": "Spinach (Palak)", "max_ec": "2.0–3.5 dS/m", "note": "Performs well in mildly saline garden plots"},
        {"crop": "Tomato", "max_ec": "2.5 dS/m", "note": "Yield drops above 2.5 dS/m; needs organic mulch"},
        {"crop": "Rice (Salt-tolerant varieties like CSR-30, CSR-36)", "max_ec": "3.0 dS/m", "note": "Standing water helps leach salt if drainage exists"},
        {"crop": "Sweet Potato", "max_ec": "1.5–2.5 dS/m", "note": "Grows best below 2.0 dS/m; avoid high salt"},
        {"crop": "Maize & Groundnut", "max_ec": "1.7–2.5 dS/m", "note": "Moderately sensitive at germination; mulch ridges"},
        {"crop": "Soybean", "max_ec": "2.5–3.0 dS/m", "note": "Tolerates mild salinity in well-drained black soil"},
    ],
    "sensitive": [
        {"crop": "Onion & Garlic", "max_ec": "1.2 dS/m", "note": "Very sensitive; bulb size drops sharply"},
        {"crop": "Potato", "max_ec": "1.7 dS/m", "note": "Sensitive to salt burn and chloride accumulation"},
        {"crop": "Chickpea (Chana), Tur & Beans", "max_ec": "1.0–1.5 dS/m", "note": "Pulses are sensitive to rootzone salinity"},
        {"crop": "Turmeric & Banana", "max_ec": "1.2–1.5 dS/m", "note": "Requires sweet irrigation water and rich organic mulch"},
    ],
}

# Verified general ICAR / SAU baseline fertilizer ranges (kg per acre) & organic alternatives
FERTILIZER_GUIDE: dict[str, dict] = {
    "Sweet Potato": {
        "npk_kg_per_acre": {"N": 30, "P2O5": 20, "K2O": 40},
        "organic_options": [
            "Well-decomposed Cow Dung Manure (FYM): 4–5 tonnes/acre during land preparation",
            "Vermicompost: 1–1.5 tonnes/acre mixed into ridges",
            "Neem Cake: 100 kg/acre to deter soil pests & supply slow nitrogen",
            "Wood Ash / Bio-Potash: helpful for root tuber bulking",
        ],
        "chemical_schedule": [
            {"stage": "Basal (At planting)", "urea_kg": 32, "dap_kg": 43, "mop_kg": 33, "note": "Half Urea + full DAP + half MOP incorporated into ridges"},
            {"stage": "Top Dress (30–35 days after planting)", "urea_kg": 32, "dap_kg": 0, "mop_kg": 33, "note": "Remaining Urea + MOP during earthing-up; avoid excess N or vines grow too leafy with small tubers"},
        ],
        "application_method": "Apply fertilizers 5–8 cm beside the vine base inside the ridge furrow and cover with moist soil (band placement + earthing up).",
    },
    "Tomato": {
        "npk_kg_per_acre": {"N": 50, "P2O5": 35, "K2O": 40},
        "organic_options": [
            "Cow Dung Manure (FYM): 8–10 tonnes/acre before transplanting",
            "Vermicompost: 1.5–2 tonnes/acre + Trichoderma enrichment",
            "Neem Cake: 150 kg/acre for nematode & wilt suppression",
            "Jeevamrutha drench: 200 litres/acre with irrigation every 15 days",
        ],
        "chemical_schedule": [
            {"stage": "Basal (Before transplanting)", "urea_kg": 30, "dap_kg": 76, "mop_kg": 33, "note": "Full Phosphorus (DAP), half Potash (MOP), and one-third Nitrogen"},
            {"stage": "Top Dress 1 (25–30 DAT)", "urea_kg": 35, "dap_kg": 0, "mop_kg": 17, "note": "Before flowering; follow with light irrigation"},
            {"stage": "Top Dress 2 (45–50 DAT)", "urea_kg": 35, "dap_kg": 0, "mop_kg": 17, "note": "During fruit setting for size & firmness"},
        ],
        "application_method": "Place fertilizers in a ring 8–10 cm away from stem and irrigate gently. Never drop Urea directly on wet leaves.",
    },
    "Potato": {
        "npk_kg_per_acre": {"N": 60, "P2O5": 35, "K2O": 50},
        "organic_options": [
            "Well-rotted FYM / Compost: 8 tonnes/acre",
            "Vermicompost: 2 tonnes/acre + Azotobacter + PSB biofertilizer",
            "Mustard / Neem Cake: 100 kg/acre",
        ],
        "chemical_schedule": [
            {"stage": "Basal (At planting in furrows)", "urea_kg": 45, "dap_kg": 76, "mop_kg": 83, "note": "Full DAP & MOP + half Urea placed 4 cm below/beside seed tubers"},
            {"stage": "Top Dress (30–35 DAP at earthing-up)", "urea_kg": 65, "dap_kg": 0, "mop_kg": 0, "note": "Apply before earthing up soil onto ridges"},
        ],
        "application_method": "Keep chemical fertilizer 3–4 cm away from cut seed tubers to avoid rotting. Potash improves tuber skin & storage life.",
    },
    "Rice": {
        "npk_kg_per_acre": {"N": 48, "P2O5": 24, "K2O": 24},
        "organic_options": [
            "Green Manuring (Dhaincha / Sunnhemp) ploughed in 15 days before transplanting",
            "Cow Dung Manure (FYM): 4–5 tonnes/acre",
            "Azospirillum + Phosphobacteria (2 kg/acre each) + Blue Green Algae / Azolla",
        ],
        "chemical_schedule": [
            {"stage": "Basal (Last puddling)", "urea_kg": 26, "dap_kg": 52, "mop_kg": 20, "note": "Drain water to thin film before applying"},
            {"stage": "Active Tillering (20–25 DAT)", "urea_kg": 33, "dap_kg": 0, "mop_kg": 0, "note": "Use Leaf Colour Chart (LCC) before adding extra Urea"},
            {"stage": "Panicle Initiation (40–45 DAT)", "urea_kg": 33, "dap_kg": 0, "mop_kg": 20, "note": "Potash at panicle stage reduces blast and improves grain filling"},
        ],
        "application_method": "Broadcast evenly when field has only 2–3 cm shallow water (never deep flowing water, which wastes Urea).",
    },
    "Wheat": {
        "npk_kg_per_acre": {"N": 50, "P2O5": 24, "K2O": 16},
        "organic_options": [
            "FYM / Compost: 4–5 tonnes/acre before final ploughing",
            "Vermicompost: 1.5 tonnes/acre + Azotobacter seed treatment",
        ],
        "chemical_schedule": [
            {"stage": "Basal (At sowing)", "urea_kg": 33, "dap_kg": 52, "mop_kg": 27, "note": "Drilled below seed during sowing"},
            {"stage": "First Irrigation / CRI Stage (21 DAS)", "urea_kg": 33, "dap_kg": 0, "mop_kg": 0, "note": "Broadcast right before or after Crown Root Initiation irrigation"},
            {"stage": "Second Irrigation (40–45 DAS)", "urea_kg": 30, "dap_kg": 0, "mop_kg": 0, "note": "Boosts tiller survival & ear length"},
        ],
        "application_method": "Drill basal DAP/MOP with seed drill; broadcast top-dress Urea in evening on moist soil before light irrigation.",
    },
    "Cotton": {
        "npk_kg_per_acre": {"N": 48, "P2O5": 24, "K2O": 24},
        "organic_options": [
            "Well-decomposed Cow Dung Manure (FYM): 4–5 tonnes/acre before sowing",
            "Vermicompost: 1.5 tonnes/acre + Azotobacter + PSB",
            "Neem Cake: 100 kg/acre in furrows to reduce root pests",
        ],
        "chemical_schedule": [
            {"stage": "Basal (At sowing)", "urea_kg": 18, "dap_kg": 52, "mop_kg": 20, "note": "Full P + half K + one-fourth N"},
            {"stage": "Square Formation (30–35 DAS)", "urea_kg": 35, "dap_kg": 0, "mop_kg": 0, "note": "Apply beside rows and follow with inter-cultivation"},
            {"stage": "Flowering / Boll Development (60 DAS)", "urea_kg": 35, "dap_kg": 0, "mop_kg": 20, "note": "Potash boosts boll weight & fiber strength"},
        ],
        "application_method": "Spot/band place 5–7 cm away from plant base after weeding when soil is moist.",
    },
    "Onion": {
        "npk_kg_per_acre": {"N": 45, "P2O5": 25, "K2O": 30},
        "organic_options": [
            "Well-rotted FYM / Compost: 8 tonnes/acre (20 days before transplanting)",
            "Vermicompost: 1.5–2 tonnes/acre + Sulphur (15 kg/acre for pungency & storage)",
        ],
        "chemical_schedule": [
            {"stage": "Basal (Before transplanting)", "urea_kg": 22, "dap_kg": 54, "mop_kg": 50, "note": "Full P & K + one-third N"},
            {"stage": "Top Dress 1 (30 DAT)", "urea_kg": 33, "dap_kg": 0, "mop_kg": 0, "note": "Vegetative leaf growth"},
            {"stage": "Top Dress 2 (45 DAT)", "urea_kg": 33, "dap_kg": 0, "mop_kg": 0, "note": "Stop nitrogen after 50 DAT or bulbs rot in storage"},
        ],
        "application_method": "Broadcast lightly between raised-bed rows followed by gentle irrigation.",
    },
    "Chilli": {
        "npk_kg_per_acre": {"N": 50, "P2O5": 30, "K2O": 30},
        "organic_options": [
            "Cow Dung Manure (FYM): 8 tonnes/acre + Neem Cake (150 kg/acre)",
            "Vermicompost: 2 tonnes/acre + Trichoderma harzianum",
        ],
        "chemical_schedule": [
            {"stage": "Basal (Transplanting)", "urea_kg": 25, "dap_kg": 65, "mop_kg": 25, "note": "Mix in ridges before transplanting"},
            {"stage": "Top Dress (30 & 60 DAT)", "urea_kg": 55, "dap_kg": 0, "mop_kg": 25, "note": "Split across 30 DAT and 60 DAT"},
        ],
        "application_method": "Ring placement 8 cm around stem; irrigate right after application.",
    },
    "Maize": {
        "npk_kg_per_acre": {"N": 55, "P2O5": 25, "K2O": 20},
        "organic_options": [
            "FYM / Compost: 4–5 tonnes/acre",
            "Azospirillum + PSB biofertilizer seed treatment",
        ],
        "chemical_schedule": [
            {"stage": "Basal (At sowing)", "urea_kg": 22, "dap_kg": 54, "mop_kg": 33, "note": "Band place 5 cm beside seed row"},
            {"stage": "Knee-High (25–30 DAS)", "urea_kg": 44, "dap_kg": 0, "mop_kg": 0, "note": "Apply before earthing up"},
            {"stage": "Tasseling (45–50 DAS)", "urea_kg": 44, "dap_kg": 0, "mop_kg": 0, "note": "Crucial for cob filling"},
        ],
        "application_method": "Side-dress 5 cm away from rows and earth up soil.",
    },
    "Banana": {
        "npk_kg_per_acre": {"N": 120, "P2O5": 45, "K2O": 160},
        "organic_options": [
            "Well-rotted FYM: 10–12 kg per pit + Vermicompost 2 kg per plant",
            "Neem Cake: 500 g per pit + Azospirillum & PSB",
        ],
        "chemical_schedule": [
            {"stage": "Early Vegetative (2nd & 3rd Month)", "urea_kg": 80, "dap_kg": 98, "mop_kg": 80, "note": "Split evenly around active feeder roots"},
            {"stage": "Mid Growth & Shooting (4th–6th Month)", "urea_kg": 130, "dap_kg": 0, "mop_kg": 185, "note": "Heavy Potash improves bunch weight and sweetness"},
        ],
        "application_method": "Apply in a circular basin 30–45 cm from pseudostem or via drip fertigation.",
    },
    "Sugarcane": {
        "npk_kg_per_acre": {"N": 100, "P2O5": 40, "K2O": 40},
        "organic_options": [
            "FYM / Pressmud Compost: 8–10 tonnes/acre + Trash Mulching",
            "Acetobacter / Azospirillum + PSB biofertilizers (4 kg/acre)",
        ],
        "chemical_schedule": [
            {"stage": "Basal (At planting)", "urea_kg": 30, "dap_kg": 87, "mop_kg": 33, "note": "Place in furrows beneath setts"},
            {"stage": "Tillering (45 & 90 DAP)", "urea_kg": 150, "dap_kg": 0, "mop_kg": 33, "note": "Split at 45 and 90 days during earthing up"},
        ],
        "application_method": "Place along furrow sides and earth up soil cleanly.",
    },
    "Groundnut": {
        "npk_kg_per_acre": {"N": 10, "P2O5": 20, "K2O": 15},
        "organic_options": [
            "FYM / Compost: 4 tonnes/acre + Rhizobium seed inoculation",
            "Gypsum: 160–200 kg/acre at flowering (35–40 DAS) for Calcium & Sulphur pod filling!",
        ],
        "chemical_schedule": [
            {"stage": "Basal (At sowing)", "urea_kg": 10, "dap_kg": 43, "mop_kg": 25, "note": "Legume fixes own nitrogen; avoid excess Urea"},
            {"stage": "Flowering / Pegging (35–40 DAS)", "urea_kg": 0, "dap_kg": 0, "mop_kg": 0, "note": "Broadcast 200 kg Gypsum/acre near base before light earthing-up"},
        ],
        "application_method": "Drill basal NPK at sowing; spread Gypsum around pegs at flowering.",
    },
    "Soybean": {
        "npk_kg_per_acre": {"N": 12, "P2O5": 32, "K2O": 16},
        "organic_options": [
            "FYM: 3–4 tonnes/acre + Bradyrhizobium japonicum + PSB seed inoculation",
            "Sulphur (10 kg/acre) improves oil and protein content",
        ],
        "chemical_schedule": [
            {"stage": "Basal (At sowing)", "urea_kg": 0, "dap_kg": 70, "mop_kg": 27, "note": "DAP supplies full starter N and P"},
        ],
        "application_method": "Drill below seed at sowing; avoid top-dressing Urea unnecessarily.",
    },
    "Mustard": {
        "npk_kg_per_acre": {"N": 35, "P2O5": 16, "K2O": 12},
        "organic_options": [
            "FYM / Compost: 4 tonnes/acre + Azotobacter + Sulphur (15 kg/acre for higher oil %)",
        ],
        "chemical_schedule": [
            {"stage": "Basal (At sowing)", "urea_kg": 25, "dap_kg": 35, "mop_kg": 20, "note": "Include 15 kg agricultural Sulphur or use SSP instead of DAP"},
            {"stage": "First Irrigation (25–30 DAS)", "urea_kg": 36, "dap_kg": 0, "mop_kg": 0, "note": "Top-dress before first irrigation"},
        ],
        "application_method": "Drill basal dose at sowing; broadcast top-dress before first irrigation.",
    },
    "Chickpea (Chana)": {
        "npk_kg_per_acre": {"N": 8, "P2O5": 20, "K2O": 8},
        "organic_options": [
            "FYM: 2–3 tonnes/acre + Rhizobium + PSB + Trichoderma seed coating",
        ],
        "chemical_schedule": [
            {"stage": "Basal (At sowing)", "urea_kg": 0, "dap_kg": 43, "mop_kg": 13, "note": "Starter dose only; pulses fix atmospheric nitrogen"},
        ],
        "application_method": "Place with seed drill at sowing; spray 2% Urea/DAP only if moisture stress occurs at flowering.",
    },
    "Tur (Pigeon Pea)": {
        "npk_kg_per_acre": {"N": 10, "P2O5": 20, "K2O": 10},
        "organic_options": [
            "FYM: 3 tonnes/acre + Rhizobium + PSB biofertilizer",
        ],
        "chemical_schedule": [
            {"stage": "Basal (At sowing)", "urea_kg": 5, "dap_kg": 43, "mop_kg": 17, "note": "Full starter dose in furrows"},
        ],
        "application_method": "Drill in sowing rows; apply zinc/sulphur if soil test is deficient.",
    },
    "Turmeric": {
        "npk_kg_per_acre": {"N": 50, "P2O5": 25, "K2O": 50},
        "organic_options": [
            "Cow Dung Manure (FYM): 10 tonnes/acre + Leaf Mulch (5 tonnes/acre)",
            "Vermicompost: 2 tonnes/acre + Neem Cake 200 kg/acre",
        ],
        "chemical_schedule": [
            {"stage": "Basal (At planting)", "urea_kg": 20, "dap_kg": 54, "mop_kg": 40, "note": "Incorporate into raised beds"},
            {"stage": "Top Dress (45 & 90 DAP)", "urea_kg": 70, "dap_kg": 0, "mop_kg": 43, "note": "Split at 45 and 90 days before earthing-up & mulching"},
        ],
        "application_method": "Apply along beds and cover immediately with green/dry leaf mulch and moist soil.",
    },
    "Ragi (Finger Millet)": {
        "npk_kg_per_acre": {"N": 25, "P2O5": 16, "K2O": 12},
        "organic_options": [
            "FYM / Compost: 3–4 tonnes/acre + Azospirillum & PSB (2 kg/acre)",
        ],
        "chemical_schedule": [
            {"stage": "Basal (At sowing/transplanting)", "urea_kg": 15, "dap_kg": 35, "mop_kg": 20, "note": "Full P & K + half N"},
            {"stage": "Top Dress (30 DAS/DAT)", "urea_kg": 26, "dap_kg": 0, "mop_kg": 0, "note": "Apply when soil has good rain moisture"},
        ],
        "application_method": "Broadcast evenly after weeding when soil is moist.",
    },
}

DEFAULT_FERTILIZER_PROFILE = {
    "npk_kg_per_acre": {"N": 40, "P2O5": 25, "K2O": 25},
    "organic_options": [
        "Well-decomposed Cow Dung Manure (FYM): 4–5 tonnes/acre",
        "Vermicompost: 1–1.5 tonnes/acre",
        "Neem Cake: 100 kg/acre + Biofertilizers (Azotobacter/PSB)",
    ],
    "chemical_schedule": [
        {"stage": "Basal (At planting/sowing)", "urea_kg": 25, "dap_kg": 54, "mop_kg": 21, "note": "Full P, half K, one-third N"},
        {"stage": "Top Dress (30 days after planting)", "urea_kg": 42, "dap_kg": 0, "mop_kg": 21, "note": "Apply near root zone with soil moisture"},
    ],
    "application_method": "Apply near root zone (5–8 cm away from stem) into moist soil; never broadcast on dry cracked ground or before heavy rain.",
}

ORGANIC_VS_CHEMICAL_COMPARISON = [
    {"factor": "Nutrient Release", "organic": "Slow & steady over months", "chemical": "Fast & immediate boost"},
    {"factor": "Soil Microbes & Earthworms", "organic": "Feeds beneficial microbes & earthworms", "chemical": "Overuse reduces microbial life & hardens soil"},
    {"factor": "Water Holding Capacity", "organic": "Improves sponge-like moisture retention", "chemical": "No improvement; high salts increase water stress"},
    {"factor": "Cost & Self-Reliance", "organic": "Low cash cost if made on farm (cow dung/compost)", "chemical": "Higher recurring cash expense each season"},
    {"factor": "Best Farming Strategy", "organic": "Use as soil foundation (50–70% nutrients)", "chemical": "Use targeted small split doses guided by Soil Health Card"},
]

# KVK Directory & Official Helplines
KVK_DIRECTORY = [
    {"state": "Karnataka", "district": "Mandya", "kvk_name": "KVK Mandya (V.C. Farm, UAS Bengaluru)", "phone": "08232-277456", "specialty": "Sugarcane, Paddy, Tomato, Horticulture & Soil Testing"},
    {"state": "Karnataka", "district": "Bengaluru Rural", "kvk_name": "KVK Doddaballapur / ICAR-IIHR Hesaraghatta", "phone": "080-28466420", "specialty": "Vegetables, Tomato, Banana, Protected Cultivation"},
    {"state": "Karnataka", "district": "Mysuru", "kvk_name": "KVK Suttur (Mysuru)", "phone": "08221-232218", "specialty": "Pulses, Millets, Paddy, Integrated Farming"},
    {"state": "Karnataka", "district": "Belagavi", "kvk_name": "KVK Tukkanatti (Gokak, Belagavi)", "phone": "08332-284929", "specialty": "Sweet Potato, Sugarcane, Maize, Soil Salinity"},
    {"state": "Karnataka", "district": "Dharwad", "kvk_name": "KVK Saidapur Farm (UAS Dharwad)", "phone": "0836-2444272", "specialty": "Cotton, Chilli, Soybean, Chickpea, Groundnut"},
    {"state": "Maharashtra", "district": "Pune", "kvk_name": "KVK Baramati (Pune)", "phone": "02112-255207", "specialty": "Onion, Tomato, Drip Irrigation, Soil Salinity"},
    {"state": "Maharashtra", "district": "Nashik", "kvk_name": "KVK Yashwantrao Chavan (Nashik)", "phone": "0253-2318238", "specialty": "Onion, Grapes, Tomato Disease Management"},
    {"state": "Maharashtra", "district": "Latur", "kvk_name": "KVK Latur (VNMKV)", "phone": "02382-243292", "specialty": "Soybean, Tur, Chickpea, Rainfed Farming"},
    {"state": "Uttar Pradesh", "district": "Lucknow", "kvk_name": "ICAR-CISH / KVK Lucknow", "phone": "0522-2841022", "specialty": "Potato, Wheat, Mango, Soil Reclamation"},
    {"state": "Uttar Pradesh", "district": "Agra", "kvk_name": "KVK Bichpuri (Agra)", "phone": "0562-2636446", "specialty": "Potato, Mustard, Wheat, Saline Groundwater"},
    {"state": "Punjab", "district": "Ludhiana", "kvk_name": "KVK Samrala (PAU Ludhiana)", "phone": "01628-261597", "specialty": "Wheat, Paddy, Direct Seeded Rice, Soil Health"},
    {"state": "Haryana", "district": "Karnal", "kvk_name": "ICAR-CSSRI / KVK Karnal", "phone": "0184-2291156", "specialty": "Saline & Sodic Soil Reclamation, Salt-Tolerant Wheat/Rice"},
    {"state": "Tamil Nadu", "district": "Coimbatore", "kvk_name": "KVK TNAU Coimbatore", "phone": "0422-6611306", "specialty": "Banana, Cotton, Turmeric, Drip Fertigation"},
    {"state": "Andhra Pradesh", "district": "Guntur", "kvk_name": "KVK Lam Farm (ANGRAU Guntur)", "phone": "0863-2524017", "specialty": "Chilli, Cotton, Rice, Pest Advisory"},
    {"state": "Telangana", "district": "Hyderabad / Ranga Reddy", "kvk_name": "KVK Gaddipally / PJTSAU Rajendranagar", "phone": "040-24015011", "specialty": "Rice, Cotton, Maize, Turmeric, Micro-Irrigation"},
    {"state": "Madhya Pradesh", "district": "Indore", "kvk_name": "KVK Kasturbagram (Indore)", "phone": "0731-2874240", "specialty": "Soybean, Chickpea, Wheat, Onion"},
    {"state": "Gujarat", "district": "Rajkot", "kvk_name": "KVK Targhadia (JAU Rajkot)", "phone": "0281-2784260", "specialty": "Groundnut, Cotton, Coastal Salinity Management"},
    {"state": "Rajasthan", "district": "Bharatpur", "kvk_name": "ICAR-DRMR / KVK Kumher (Bharatpur)", "phone": "05644-260495", "specialty": "Mustard, Wheat, Chickpea, Saline Irrigation"},
    {"state": "Odisha", "district": "Cuttack", "kvk_name": "KVK Santhapur / ICAR-NRRI Cuttack", "phone": "0671-2367757", "specialty": "Rice, Sweet Potato, Coastal Flood/Salt Stress"},
    {"state": "Bihar", "district": "Patna / Purnia", "kvk_name": "KVK Barh / KVK Purnia", "phone": "06132-242228", "specialty": "Maize, Wheat, Potato, Banana"},
    {"state": "All India", "district": "National Helpline", "kvk_name": "Kisan Call Centre (Ministry of Agriculture)", "phone": "1800-180-1551", "specialty": "Free 22-language Toll-Free Farmer Support (6 AM – 10 PM)"},
]

# Official Government of India MSP & clearly labelled historical reference ranges
# NOTE: Never labelled as live prices! Strictly marked as Reference MSP / Benchmark Sample.
MSP_AND_BENCHMARK_REFERENCE: dict[str, dict] = {
    "Rice": {
        "msp_2025_26": 2300,
        "unit": "₹/Quintal",
        "msp_note": "GoI MSP Common Paddy reference (~₹2,300/qtl)",
        "reference_mandis": [
            {"state": "Karnataka", "mandi": "Mandya APMC", "min": 2180, "max": 2650, "modal": 2420},
            {"state": "Karnataka", "mandi": "Raichur APMC", "min": 2250, "max": 2850, "modal": 2540},
            {"state": "Punjab", "mandi": "Khanna Mandi", "min": 2300, "max": 2480, "modal": 2360},
            {"state": "Andhra Pradesh", "mandi": "Guntur APMC", "min": 2200, "max": 2700, "modal": 2450},
        ],
    },
    "Wheat": {
        "msp_2025_26": 2425,
        "unit": "₹/Quintal",
        "msp_note": "GoI MSP Wheat reference (~₹2,425/qtl)",
        "reference_mandis": [
            {"state": "Punjab", "mandi": "Ludhiana Mandi", "min": 2400, "max": 2580, "modal": 2475},
            {"state": "Uttar Pradesh", "mandi": "Lucknow Mandi", "min": 2350, "max": 2550, "modal": 2440},
            {"state": "Madhya Pradesh", "mandi": "Indore Mandi", "min": 2425, "max": 2850, "modal": 2620},
            {"state": "Karnataka", "mandi": "Hubballi APMC", "min": 2480, "max": 2950, "modal": 2710},
        ],
    },
    "Tomato": {
        "msp_2025_26": None,
        "unit": "₹/Quintal",
        "msp_note": "No fixed MSP (seasonal perishable; market-driven)",
        "reference_mandis": [
            {"state": "Karnataka", "mandi": "Kolar APMC", "min": 1200, "max": 2600, "modal": 1900},
            {"state": "Karnataka", "mandi": "Bengaluru (Binny Mill)", "min": 1500, "max": 2900, "modal": 2200},
            {"state": "Maharashtra", "mandi": "Pimpalgaon APMC", "min": 1100, "max": 2450, "modal": 1800},
            {"state": "Andhra Pradesh", "mandi": "Madanapalle APMC", "min": 1300, "max": 2700, "modal": 2050},
        ],
    },
    "Potato": {
        "msp_2025_26": None,
        "unit": "₹/Quintal",
        "msp_note": "No fixed MSP (TOP crop; seasonal range)",
        "reference_mandis": [
            {"state": "Uttar Pradesh", "mandi": "Agra Mandi", "min": 1150, "max": 1850, "modal": 1500},
            {"state": "Karnataka", "mandi": "Hassan APMC", "min": 1500, "max": 2400, "modal": 1950},
            {"state": "Maharashtra", "mandi": "Pune (Gultekdi)", "min": 1450, "max": 2300, "modal": 1880},
            {"state": "Punjab", "mandi": "Jalandhar Mandi", "min": 1100, "max": 1750, "modal": 1420},
        ],
    },
    "Sweet Potato": {
        "msp_2025_26": None,
        "unit": "₹/Quintal",
        "msp_note": "No fixed MSP (high seasonal demand during festivals/winter)",
        "reference_mandis": [
            {"state": "Karnataka", "mandi": "Belagavi APMC", "min": 1600, "max": 2800, "modal": 2200},
            {"state": "Karnataka", "mandi": "Bengaluru KR Market", "min": 1900, "max": 3200, "modal": 2550},
            {"state": "Odisha", "mandi": "Cuttack Mandi", "min": 1500, "max": 2500, "modal": 2000},
            {"state": "Maharashtra", "mandi": "Pune APMC", "min": 1800, "max": 3000, "modal": 2400},
        ],
    },
    "Onion": {
        "msp_2025_26": None,
        "unit": "₹/Quintal",
        "msp_note": "No fixed MSP (volatile perishable; check daily arrivals)",
        "reference_mandis": [
            {"state": "Maharashtra", "mandi": "Lasalgaon APMC", "min": 1400, "max": 2700, "modal": 2100},
            {"state": "Karnataka", "mandi": "Yeshwanthpur APMC", "min": 1600, "max": 2900, "modal": 2250},
            {"state": "Karnataka", "mandi": "Hubballi APMC", "min": 1350, "max": 2550, "modal": 1980},
        ],
    },
    "Cotton": {
        "msp_2025_26": 7121,
        "unit": "₹/Quintal",
        "msp_note": "GoI MSP Medium Staple Cotton (~₹7,121/qtl; Long Staple ~₹7,521/qtl)",
        "reference_mandis": [
            {"state": "Karnataka", "mandi": "Raichur APMC", "min": 6800, "max": 7650, "modal": 7220},
            {"state": "Maharashtra", "mandi": "Akola APMC", "min": 6900, "max": 7550, "modal": 7250},
            {"state": "Gujarat", "mandi": "Rajkot APMC", "min": 7000, "max": 7750, "modal": 7380},
        ],
    },
    "Maize": {
        "msp_2025_26": 2225,
        "unit": "₹/Quintal",
        "msp_note": "GoI MSP Maize (~₹2,225/qtl)",
        "reference_mandis": [
            {"state": "Karnataka", "mandi": "Davanagere APMC", "min": 2100, "max": 2480, "modal": 2290},
            {"state": "Karnataka", "mandi": "Haveri APMC", "min": 2080, "max": 2420, "modal": 2260},
            {"state": "Bihar", "mandi": "Gulabbagh Mandi", "min": 2050, "max": 2380, "modal": 2210},
        ],
    },
    "Chilli": {
        "msp_2025_26": None,
        "unit": "₹/Quintal",
        "msp_note": "No fixed MSP (price depends heavily on variety: Byadgi, Guntur, Teja)",
        "reference_mandis": [
            {"state": "Karnataka", "mandi": "Byadgi APMC", "min": 14000, "max": 26000, "modal": 19500},
            {"state": "Andhra Pradesh", "mandi": "Guntur APMC", "min": 12500, "max": 22000, "modal": 17000},
        ],
    },
    "Banana": {
        "msp_2025_26": None,
        "unit": "₹/Quintal",
        "msp_note": "No fixed MSP (varies by variety: Yelakki, Grand Naine/G9)",
        "reference_mandis": [
            {"state": "Karnataka", "mandi": "Bengaluru Binny Mill", "min": 1800, "max": 4200, "modal": 2800},
            {"state": "Tamil Nadu", "mandi": "Trichy Banana Market", "min": 1500, "max": 3400, "modal": 2400},
        ],
    },
    "Sugarcane": {
        "msp_2025_26": 340,
        "unit": "₹/Quintal",
        "msp_note": "GoI FRP Sugarcane reference (~₹340/qtl at 10.25% recovery)",
        "reference_mandis": [
            {"state": "Karnataka", "mandi": "Mandya Sugar Belt", "min": 315, "max": 360, "modal": 340},
            {"state": "Maharashtra", "mandi": "Kolhapur Sugar Zone", "min": 320, "max": 370, "modal": 345},
            {"state": "Uttar Pradesh", "mandi": "Meerut SAP Zone", "min": 350, "max": 370, "modal": 360},
        ],
    },
    "Groundnut": {
        "msp_2025_26": 6783,
        "unit": "₹/Quintal",
        "msp_note": "GoI MSP Groundnut in shell (~₹6,783/qtl)",
        "reference_mandis": [
            {"state": "Gujarat", "mandi": "Rajkot APMC", "min": 6100, "max": 7150, "modal": 6650},
            {"state": "Karnataka", "mandi": "Challakere APMC", "min": 5950, "max": 6950, "modal": 6500},
            {"state": "Rajasthan", "mandi": "Bikaner Mandi", "min": 6050, "max": 7000, "modal": 6580},
        ],
    },
    "Soybean": {
        "msp_2025_26": 4892,
        "unit": "₹/Quintal",
        "msp_note": "GoI MSP Yellow Soybean (~₹4,892/qtl)",
        "reference_mandis": [
            {"state": "Madhya Pradesh", "mandi": "Indore Mandi", "min": 4450, "max": 5100, "modal": 4780},
            {"state": "Maharashtra", "mandi": "Latur APMC", "min": 4500, "max": 5150, "modal": 4820},
            {"state": "Karnataka", "mandi": "Bidar APMC", "min": 4400, "max": 4980, "modal": 4700},
        ],
    },
    "Mustard": {
        "msp_2025_26": 5950,
        "unit": "₹/Quintal",
        "msp_note": "GoI MSP Rapeseed/Mustard (~₹5,950/qtl)",
        "reference_mandis": [
            {"state": "Rajasthan", "mandi": "Bharatpur Mandi", "min": 5500, "max": 6250, "modal": 5900},
            {"state": "Uttar Pradesh", "mandi": "Agra Mandi", "min": 5450, "max": 6150, "modal": 5820},
            {"state": "Haryana", "mandi": "Hisar Mandi", "min": 5550, "max": 6300, "modal": 5950},
        ],
    },
    "Chickpea (Chana)": {
        "msp_2025_26": 5650,
        "unit": "₹/Quintal",
        "msp_note": "GoI MSP Gram/Chana (~₹5,650/qtl)",
        "reference_mandis": [
            {"state": "Madhya Pradesh", "mandi": "Indore Mandi", "min": 5400, "max": 6200, "modal": 5800},
            {"state": "Karnataka", "mandi": "Kalaburagi APMC", "min": 5500, "max": 6350, "modal": 5920},
            {"state": "Maharashtra", "mandi": "Akola APMC", "min": 5350, "max": 6100, "modal": 5750},
        ],
    },
    "Tur (Pigeon Pea)": {
        "msp_2025_26": 7550,
        "unit": "₹/Quintal",
        "msp_note": "GoI MSP Arhar/Tur (~₹7,550/qtl)",
        "reference_mandis": [
            {"state": "Karnataka", "mandi": "Kalaburagi APMC", "min": 7600, "max": 9800, "modal": 8650},
            {"state": "Maharashtra", "mandi": "Latur APMC", "min": 7500, "max": 9600, "modal": 8500},
            {"state": "Telangana", "mandi": "Tandur Market", "min": 7450, "max": 9400, "modal": 8400},
        ],
    },
    "Turmeric": {
        "msp_2025_26": None,
        "unit": "₹/Quintal",
        "msp_note": "No fixed MSP (varies by curing quality & curcumin %)",
        "reference_mandis": [
            {"state": "Maharashtra", "mandi": "Sangli APMC", "min": 11500, "max": 16500, "modal": 13800},
            {"state": "Telangana", "mandi": "Nizamabad APMC", "min": 11000, "max": 15800, "modal": 13200},
            {"state": "Tamil Nadu", "mandi": "Erode Turmeric Market", "min": 11800, "max": 16800, "modal": 14100},
        ],
    },
    "Ragi (Finger Millet)": {
        "msp_2025_26": 4290,
        "unit": "₹/Quintal",
        "msp_note": "GoI MSP Ragi (~₹4,290/qtl)",
        "reference_mandis": [
            {"state": "Karnataka", "mandi": "Mandya APMC", "min": 3800, "max": 4550, "modal": 4250},
            {"state": "Karnataka", "mandi": "Tumakuru APMC", "min": 3850, "max": 4600, "modal": 4290},
            {"state": "Tamil Nadu", "mandi": "Krishnagiri Market", "min": 3700, "max": 4450, "modal": 4100},
        ],
    },
}

CROP_PLAN_PROFILES: dict[str, dict] = {
    "Sweet Potato": {
        "duration_days": 115,
        "season": "Kharif (June–July) / Rabi (Oct–Nov)",
        "varieties": "Sree Arun, Sree Varun, Gouri, Bhu Sona (orange-fleshed), Local Red",
        "seed_rate": "25,000–30,000 vine cuttings (20–25 cm long with 3–4 nodes) per acre",
        "land_prep": "Deep plough 2–3 times; add 5 tonnes cow dung manure; form ridges 60 cm apart.",
        "planting": "Plant cuttings at 60 × 20 cm spacing at a 45° angle keeping 2 nodes buried.",
        "watering": "Irrigate right after planting, then every 7–10 days. Stop irrigation 12 days before harvest.",
        "fertilizer": "Basal: 43 kg DAP + 32 kg Urea + 33 kg MOP/acre. Top dress 32 kg Urea + 33 kg MOP at 30 days.",
        "disease_watch": "Inspect for sweet potato weevil (seal soil cracks by earthing up) & feathered leaf mottle.",
        "harvesting": "105–120 days when leaves turn yellow and tuber latex dries white cleanly without turning black.",
    },
    "Tomato": {
        "duration_days": 110,
        "season": "Kharif / Rabi / Summer (Year-round with tolerant hybrids)",
        "varieties": "Arka Rakshak, Arka Samrat, Pusa Ruby, Abhinav",
        "seed_rate": "100–120 g hybrid seed or 10,000–12,000 nursery seedlings per acre",
        "land_prep": "Plough deeply, incorporate 8–10 tonnes FYM + Neem Cake; make raised beds with mulch.",
        "planting": "Transplant 25-day seedlings at 60 × 45 cm (or 90 × 45 cm for indeterminate types) in evening.",
        "watering": "Light irrigation after transplanting; drip every 2–3 days during flowering/fruiting.",
        "fertilizer": "Basal DAP/MOP + split Urea at 25 DAT and 45 DAT + Calcium/Boron foliar spray at fruit set.",
        "disease_watch": "Monitor whiteflies (Leaf Curl Virus) with yellow sticky traps & check lower leaves for Early Blight.",
        "harvesting": "First picking starts 60–65 DAT at breaker/pink stage for distant mandis or red ripe for local sales.",
    },
    "Potato": {
        "duration_days": 100,
        "season": "Rabi (October–November planting in plains; Kharif in hills)",
        "varieties": "Kufri Jyoti, Kufri Bahar, Kufri Pukhraj, Kufri Chipsona-1",
        "seed_rate": "600–800 kg healthy certified seed tubers (30–40 g each) per acre",
        "land_prep": "Fine tilth ploughing + 8 tonnes FYM; prepare ridges 60 cm apart.",
        "planting": "Plant tubers 15–20 cm apart at 5–7 cm depth in moist ridges.",
        "watering": "Avoid flooding ridges; irrigate lightly every 7–10 days; stop 10–12 days before harvest for firm skin.",
        "fertilizer": "Full DAP + Potash + half Urea at planting; rest Urea at earthing-up (30 DAP).",
        "disease_watch": "Watch closely during winter fog/rain for Late Blight water-soaked spots.",
        "harvesting": "Cut haulms (vines) 10 days before digging so tuber skin hardens and stores longer.",
    },
    "Rice": {
        "duration_days": 125,
        "season": "Kharif (June–July) / Rabi-Summer (Jan–Feb)",
        "varieties": "MTU-1010, BPT-5204 (Samba Mahsuri), IR-64, CSR-36 (saline tolerant)",
        "seed_rate": "12–15 kg/acre for transplanting (8–10 kg for SRI)",
        "land_prep": "Plough, puddle soil twice with green manure/FYM, level field cleanly.",
        "planting": "Transplant 21–25 day seedlings at 20 × 15 cm (2–3 seedlings/hill).",
        "watering": "Use Alternate Wetting & Drying (AWD) — save 25% water while keeping rootzone moist during flowering.",
        "fertilizer": "Basal DAP/MOP + split Urea at 20 DAT and 40 DAT using Leaf Colour Chart.",
        "disease_watch": "Scout for diamond-shaped Blast spots, Brown Planthopper at base, and Bacterial Leaf Blight.",
        "harvesting": "Drain water 10 days before harvest; harvest when 80–85% panicles turn golden straw color.",
    },
    "Wheat": {
        "duration_days": 130,
        "season": "Rabi (November sowing)",
        "varieties": "HD-2967, HD-3086, DBW-187, KRL-210 (for saline/alkali soil)",
        "seed_rate": "40–45 kg/acre (line sowing with seed-cum-fertilizer drill)",
        "land_prep": "2–3 ploughings + planking; mix 4–5 tonnes FYM/compost.",
        "planting": "Line sow at 20–22 cm row spacing and 4–5 cm depth.",
        "watering": "6 critical irrigations: CRI (21 DAS), Tillering (40), Jointing (60), Flowering (80), Milky (100), Dough (115).",
        "fertilizer": "Basal DAP/MOP + Urea; top-dress Urea at 21 DAS (CRI) and 45 DAS.",
        "disease_watch": "Check leaves in Jan–Feb for Yellow/Brown Rust orange stripes and aphids on ears.",
        "harvesting": "Harvest when grain moisture drops to 14–16% and straw turns golden crisp.",
    },
    "Cotton": {
        "duration_days": 165,
        "season": "Kharif (May–June sowing)",
        "varieties": "RCH-659, MRC-7351, Mallika Bt, Suraj (non-Bt)",
        "seed_rate": "900 g – 1.2 kg hybrid Bt seed per acre",
        "land_prep": "Deep summer ploughing + 5 tonnes FYM/acre; form ridges 90–120 cm apart.",
        "planting": "Sow 1–2 seeds per hill at 90 × 60 cm (irrigated) or 90 × 45 cm (rainfed).",
        "watering": "Irrigate at square formation, flowering, and boll development; avoid waterlogging.",
        "fertilizer": "Basal DAP/MOP + split Urea at 30 DAS and 60 DAS with Potash.",
        "disease_watch": "Install pink bollworm pheromone traps (4/acre) and yellow sticky traps for whiteflies.",
        "harvesting": "Pick dry, fully burst bolls in 3–4 pickings after morning dew evaporates.",
    },
    "Onion": {
        "duration_days": 120,
        "season": "Kharif / Late Kharif / Rabi (Nov–Dec)",
        "varieties": "N-53 (Kharif), Bhima Super, Bhima Kiran, Arka Kalyan",
        "seed_rate": "3–4 kg seed in nursery for 1 acre transplanting",
        "land_prep": "Fine tilth + 8 tonnes well-rotted FYM + 15 kg Sulphur; form raised broadbeds.",
        "planting": "Transplant 45-day seedlings at 15 × 10 cm spacing.",
        "watering": "Light frequent irrigation every 5–7 days; stop 12–15 days before harvest for better curing.",
        "fertilizer": "Basal NPK + split Urea at 30 and 45 DAT (never apply Urea after 50 DAT).",
        "disease_watch": "Watch for thrips (silvery streaks) and Purple Blotch spots during cloudy days.",
        "harvesting": "Harvest when 50–70% tops fall over (neck fall); cure bulbs in shade for 10–12 days.",
    },
    "Chilli": {
        "duration_days": 150,
        "season": "Kharif (June–July) / Rabi (Sept–Oct)",
        "varieties": "Byadgi Kaddi, Guntur Sannam, Teja, Arka Meghana",
        "seed_rate": "150–200 g hybrid seed or 10,000 seedlings per acre",
        "land_prep": "Deep plough + 8 tonnes FYM + 150 kg Neem Cake; prepare ridges 60–75 cm apart.",
        "planting": "Transplant 35-day healthy seedlings at 60 × 45 cm spacing.",
        "watering": "Irrigate lightly every 5–7 days; avoid standing water around collar.",
        "fertilizer": "Basal DAP/MOP + split Urea & MOP at 30 and 60 DAT + Boron/Calcium foliar spray.",
        "disease_watch": "Monitor thrips/mites (Murda leaf curl) with sticky traps and Anthracnose fruit rot in rain.",
        "harvesting": "Pick green chillies from 65 DAT or bright red dried pods from 95 DAT onward.",
    },
    "Maize": {
        "duration_days": 105,
        "season": "Kharif (June–July) / Rabi (Oct–Nov)",
        "varieties": "NK-6240, 900M Gold, MAH-14-5, Bio-9681",
        "seed_rate": "7–8 kg hybrid seed per acre",
        "land_prep": "2 ploughings + 4–5 tonnes FYM; form ridges 60 cm apart.",
        "planting": "Sow at 60 × 20 cm spacing and 4 cm depth.",
        "watering": "Critical stages: Knee-high (25 DAS), Tasseling (45 DAS), and Grain filling (65 DAS).",
        "fertilizer": "Basal DAP/MOP + split Urea at 25 DAS and 45 DAS.",
        "disease_watch": "Check leaf whorls in first 35 days for Fall Armyworm & Turcicum Leaf Blight.",
        "harvesting": "Harvest when cob husks turn dry straw-yellow and grain shows a black layer at base.",
    },
    "Banana": {
        "duration_days": 330,
        "season": "June–July / Sept–Oct (Tissue culture planting)",
        "varieties": "Grand Naine (G9), Yelakki Bale, Nendran, Poovan",
        "seed_rate": "1,200 tissue-culture plants per acre (1.8 × 1.8 m spacing)",
        "land_prep": "Dig 45 × 45 × 45 cm pits; fill with 10 kg FYM + 500 g Neem Cake + topsoil.",
        "planting": "Plant hardened tissue culture plants upright and install drip lines.",
        "watering": "Drip daily or furrow every 3–4 days; banana needs consistent moisture without stagnation.",
        "fertilizer": "High Potash + Nitrogen in 6–8 splits up to bunch shooting.",
        "disease_watch": "Remove Sigatoka-spotted old leaves and check pseudostem for weevil holes.",
        "harvesting": "Harvest 11–12 months after planting when fruit angles round out and top leaves dry.",
    },
    "Sugarcane": {
        "duration_days": 340,
        "season": "Eksali (Jan–Feb) / Adsali (July–Aug) / Oct–Nov",
        "varieties": "Co-86032, Co-0238, VCF-0517, CoM-0265",
        "seed_rate": "25,000–30,000 two-bud setts (2.5–3 tonnes) per acre",
        "land_prep": "Deep ploughing + 8–10 tonnes FYM/pressmud; open ridges 90–120 cm apart.",
        "planting": "Dip setts in Carbendazim/Trichoderma; lay end-to-end in moist furrows.",
        "watering": "Irrigate every 7–10 days in summer; trash mulching saves 35% irrigation water.",
        "fertilizer": "Basal DAP/MOP + split Urea at 45 and 90 DAP during earthing-up.",
        "disease_watch": "Inspect clumps for Red Rot leaf yellowing and Early Shoot Borer dead-hearts.",
        "harvesting": "11–12 months when brix meter reaches 18–20% and lower leaves dry.",
    },
    "Groundnut": {
        "duration_days": 110,
        "season": "Kharif (June–July) / Rabi-Summer (Jan)",
        "varieties": "TMV-2, GPBD-4, Kadiri-6, GJG-22",
        "seed_rate": "40–45 kg bold kernels per acre (treated with Rhizobium + Trichoderma)",
        "land_prep": "Fine loose tilth + 4 tonnes FYM for easy peg penetration.",
        "planting": "Sow at 30 × 10 cm spacing at 4–5 cm depth.",
        "watering": "Critical irrigation at flowering (30 DAS) and pod-filling (55–75 DAS).",
        "fertilizer": "Basal DAP/MOP + 200 kg Gypsum/acre broadcast at flowering (35–40 DAS).",
        "disease_watch": "Watch for Tikka leaf spot and leaf miner / Spodoptera caterpillar.",
        "harvesting": "Pull sample plants at 105 days; harvest when 75% pods show dark inner shell markings.",
    },
    "Soybean": {
        "duration_days": 95,
        "season": "Kharif (June–July onset of monsoon)",
        "varieties": "JS-95-60, JS-20-34, DSb-21, MACS-1188",
        "seed_rate": "28–32 kg/acre (treat with Bradyrhizobium + PSB + Trichoderma)",
        "land_prep": "2 harrowings + 3–4 tonnes FYM; broad-bed furrow (BBF) protects from heavy rain.",
        "planting": "Line sow at 45 × 5 cm spacing and shallow 3 cm depth.",
        "watering": "Mostly rainfed; give 1–2 protective irrigations at pod-filling if monsoon breaks.",
        "fertilizer": "Basal 70 kg DAP + 27 kg MOP + 10 kg Sulphur/acre.",
        "disease_watch": "Use yellow sticky traps for whiteflies (Yellow Mosaic) and scout for girdle beetle.",
        "harvesting": "Harvest when 90% pods turn golden-brown and seeds rattle cleanly.",
    },
    "Mustard": {
        "duration_days": 120,
        "season": "Rabi (October sowing)",
        "varieties": "Pusa Bold, RH-749, Giriraj (DRMRIJ-31), Varuna",
        "seed_rate": "1.5–2 kg/acre",
        "land_prep": "2–3 ploughings + planking to conserve moisture + 4 tonnes FYM.",
        "planting": "Line sow at 30 × 10 cm spacing; thin extra plants at 15–20 DAS.",
        "watering": "Two key irrigations: Branching/Pre-flowering (30 DAS) and Siliqua filling (65 DAS).",
        "fertilizer": "Basal DAP/MOP + 15 kg Sulphur + top-dress Urea at 30 DAS.",
        "disease_watch": "Monitor painted bug early, aphids at flowering, and White Rust on leaf undersides.",
        "harvesting": "Harvest when 75–80% siliquae (pods) turn yellow to prevent shattering loss.",
    },
    "Chickpea (Chana)": {
        "duration_days": 110,
        "season": "Rabi (Oct–Nov sowing)",
        "varieties": "JG-11, JG-16, Vijay, JAKI-9218, Kabuli KAK-2",
        "seed_rate": "25–30 kg/acre (desi) or 35–40 kg (kabuli)",
        "land_prep": "Cloddy-to-medium tilth (avoid overly powdery soil) + 2–3 tonnes FYM.",
        "planting": "Sow at 30 × 10 cm spacing at 6–8 cm depth.",
        "watering": "1 light irrigation at pre-flowering (40 DAS) and 1 at pod development if soil cracks.",
        "fertilizer": "Basal 43 kg DAP + 13 kg MOP + Rhizobium seed treatment.",
        "disease_watch": "Watch for Fusarium wilt patches and Helicoverpa pod borer (install pheromone traps).",
        "harvesting": "Harvest when leaves turn reddish-brown and pods dry firm.",
    },
    "Tur (Pigeon Pea)": {
        "duration_days": 165,
        "season": "Kharif (June–July)",
        "varieties": "ICP-8863 (Maruti), BSMR-736, BRG-2, TS-3R",
        "seed_rate": "4–5 kg/acre (sole crop)",
        "land_prep": "Deep ploughing + 3 tonnes FYM; open drainage furrows every 3–4 rows.",
        "planting": "Sow at 90–120 × 20–30 cm spacing (great for intercropping with Soybean/Green Gram).",
        "watering": "Protective irrigation at flower bud initiation and pod filling if dry spell hits.",
        "fertilizer": "Basal 43 kg DAP + 17 kg MOP/acre + Rhizobium culture.",
        "disease_watch": "Scout for pod borer caterpillars at flowering and Sterility Mosaic pale bushy plants.",
        "harvesting": "Harvest when 80% pods turn brown and dry.",
    },
    "Turmeric": {
        "duration_days": 240,
        "season": "May–June planting",
        "varieties": "Prathibha, Salem, Erode Local, IISR Pragati",
        "seed_rate": "800–1,000 kg healthy mother/finger rhizomes per acre",
        "land_prep": "Deep plough + 10 tonnes FYM + 200 kg Neem Cake; form 15 cm high raised beds.",
        "planting": "Plant rhizomes at 30 × 20 cm and cover beds with 5 tonnes/acre green/dry leaf mulch.",
        "watering": "Irrigate every 5–7 days in dry spells; ensure rapid drainage during heavy rains.",
        "fertilizer": "Basal NPK + split Urea & MOP at 45 and 90 DAP with fresh mulching.",
        "disease_watch": "Monitor rhizome rot in wet pockets and leaf blotch spots.",
        "harvesting": "7–8 months when leaves and stems turn completely yellow and dry down.",
    },
    "Ragi (Finger Millet)": {
        "duration_days": 110,
        "season": "Kharif (June–July) / Summer irrigated (Jan–Feb)",
        "varieties": "GPU-28, GPU-48, ML-365, KMR-301",
        "seed_rate": "4 kg/acre (line sowing) or 2 kg/acre (transplanting)",
        "land_prep": "2–3 ploughings + 3–4 tonnes FYM/compost.",
        "planting": "Line sow at 22.5–30 cm rows or transplant 21-day seedlings.",
        "watering": "Drought-hardy; 1–2 protective irrigations at flowering and grain filling double yield.",
        "fertilizer": "Basal DAP/MOP + 26 kg Urea top-dress at 30 days.",
        "disease_watch": "Check for Neck Blast blackening just as fingers emerge.",
        "harvesting": "Harvest earheads when 80% fingers turn brownish-golden.",
    },
}
