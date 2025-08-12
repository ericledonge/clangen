#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script amélioré pour corriger le mélange français-anglais dans les fichiers de patrouilles
Version 2.0 - Traduction complète en français pur
"""

import json
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple, Any

class PatrolTranslationFixerV2:
    def __init__(self, patrols_dir: str):
        self.patrols_dir = Path(patrols_dir)
        self.stats = {
            'files_processed': 0,
            'files_modified': 0,
            'mixed_texts_found': 0,
            'mixed_texts_fixed': 0,
            'examples_before_after': []
        }
        
        # Patterns pour détecter le mélange français-anglais
        self.mixed_patterns = [
            r'La patrouille.*\b(the|and|of|with|in|on|at|to|for|from|by|is|are|was|were|have|has|had|will|would|could|should|can|may|might|must|finds|decides|catches|misses|approaches|sees|comes|brings|joins|leaves|thanks|promises|convinces|scents|confronts|relents|allowed|interest|joining|loner|kittypet|warrior|medicine|cat|territory|borders|camp|prey|turtle|rabbit|mouse|bird|fish|lizard|snake|frog|crab|deer|elk|squirrel|vole|shrew|mole|bat|owl|hawk|eagle|falcon|raven|crow|jay|robin|sparrow|wren|finch|bee|butterfly|dragonfly|spider|ant|beetle|worm|snail|slug|flower|herb|leaf|branch|tree|rock|stone|pebble|sand|water|river|stream|lake|pond|marsh|swamp|hill|mountain|valley|cave|den|nest|burrow|hole|path|trail|clearing|forest|woods|meadow|field|plain|desert|beach|shore|cliff|ledge|slope|peak|summit|valley|ravine|gorge|canyon|bridge|log|fallen|dead|wounded|injured|sick|healthy|strong|weak|fast|slow|big|small|large|tiny|young|old|new|fresh|stale|clean|dirty|wet|dry|hot|cold|warm|cool|bright|dark|light|heavy|soft|hard|smooth|rough|sharp|dull|sweet|bitter|sour|salty|spicy|tasty|delicious|disgusting|beautiful|ugly|pretty|handsome|cute|adorable|scary|frightening|dangerous|safe|friendly|hostile|aggressive|peaceful|calm|angry|happy|sad|excited|bored|tired|energetic|lazy|busy|free|alone|together|near|far|here|there|everywhere|nowhere|somewhere|anywhere|always|never|sometimes|often|rarely|seldom|usually|frequently|occasionally|daily|weekly|monthly|yearly|morning|afternoon|evening|night|dawn|dusk|midnight|noon|today|tomorrow|yesterday|now|then|later|sooner|early|late|before|after|during|while|until|since|ago|recently|suddenly|slowly|quickly|carefully|gently|roughly|quietly|loudly|clearly|obviously|perhaps|maybe|probably|certainly|definitely|absolutely|completely|partially|mostly|barely|hardly|almost|nearly|quite|very|extremely|incredibly|amazingly|surprisingly|fortunately|unfortunately|hopefully|thankfully|regrettably|sadly|happily|joyfully|angrily|furiously|calmly|peacefully|nervously|anxiously|worriedly|confidently|proudly|shyly|boldly|bravely|cowardly|wisely|foolishly|cleverly|stupidly|kindly|cruelly|generously|selfishly|honestly|dishonestly|truthfully|falsely|fairly|unfairly|justly|unjustly|rightly|wrongly|correctly|incorrectly|properly|improperly|appropriately|inappropriately|suitably|unsuitably|perfectly|imperfectly|excellently|poorly|badly|well|better|best|worse|worst|more|most|less|least|much|many|few|several|some|any|all|none|every|each|both|either|neither|another|other|same|different|similar|alike|unlike|opposite|contrary|reverse|forward|backward|up|down|left|right|north|south|east|west|inside|outside|above|below|over|under|through|across|around|beside|next|behind|front|back|top|bottom|side|middle|center|edge|corner|end|beginning|start|finish|first|last|second|third|final|initial|original|previous|next|following|coming|going|staying|leaving|arriving|departing|returning|visiting|meeting|greeting|welcoming|inviting|accepting|rejecting|refusing|denying|admitting|confessing|lying|telling|saying|speaking|talking|whispering|shouting|screaming|crying|laughing|smiling|frowning|grinning|sighing|yawning|breathing|panting|gasping|choking|coughing|sneezing|hiccupping|eating|drinking|swallowing|chewing|biting|licking|tasting|smelling|sniffing|hearing|listening|seeing|looking|watching|observing|noticing|spotting|finding|searching|seeking|hunting|tracking|following|chasing|running|walking|trotting|galloping|crawling|climbing|jumping|leaping|flying|swimming|diving|floating|sinking|falling|rising|lifting|carrying|dragging|pushing|pulling|holding|grasping|grabbing|catching|throwing|dropping|placing|putting|setting|laying|resting|sleeping|dreaming|waking|getting|taking|giving|receiving|sharing|keeping|losing|winning|fighting|attacking|defending|protecting|helping|assisting|supporting|encouraging|discouraging|praising|criticizing|complaining|apologizing|forgiving|blaming|accusing|defending|explaining|describing|showing|demonstrating|teaching|learning|studying|practicing|training|exercising|working|playing|relaxing|resting|enjoying|suffering|hurting|healing|treating|curing|fixing|breaking|damaging|destroying|building|creating|making|producing|growing|developing|changing|improving|worsening|increasing|decreasing|reducing|expanding|shrinking|opening|closing|starting|stopping|continuing|pausing|waiting|rushing|hurrying|delaying|postponing|canceling|planning|organizing|preparing|arranging|deciding|choosing|selecting|picking|preferring|liking|loving|hating|disliking|wanting|needing|requiring|demanding|requesting|asking|answering|replying|responding|reacting|behaving|acting|pretending|lying|cheating|stealing|borrowing|lending|buying|selling|trading|exchanging|offering|providing|supplying|delivering|sending|receiving|getting|obtaining|acquiring|gaining|earning|winning|losing|spending|saving|wasting|using|utilizing|applying|employing|hiring|firing|working|retiring|quitting|starting|beginning|finishing|ending|completing|accomplishing|achieving|succeeding|failing|trying|attempting|struggling|striving|competing|cooperating|collaborating|participating|joining|leaving|entering|exiting|arriving|departing|traveling|journeying|moving|relocating|migrating|settling|establishing|founding|creating|building|constructing|designing|planning|organizing|managing|leading|following|guiding|directing|controlling|commanding|ordering|obeying|rebelling|resisting|surrendering|submitting|yielding|compromising|negotiating|bargaining|discussing|debating|arguing|disagreeing|agreeing|consenting|refusing|accepting|rejecting|approving|disapproving|supporting|opposing|encouraging|discouraging|motivating|inspiring|influencing|persuading|convincing|tempting|seducing|attracting|repelling|fascinating|boring|interesting|entertaining|amusing|annoying|irritating|frustrating|satisfying|pleasing|disappointing|surprising|shocking|amazing|astonishing|stunning|bewildering|confusing|puzzling|mystifying|clarifying|explaining|understanding|comprehending|grasping|realizing|recognizing|identifying|distinguishing|differentiating|comparing|contrasting|matching|fitting|suiting|belonging|owning|possessing|having|holding|containing|including|excluding|involving|concerning|regarding|considering|thinking|believing|knowing|learning|discovering|exploring|investigating|researching|studying|examining|analyzing|evaluating|judging|assessing|measuring|counting|calculating|estimating|guessing|predicting|expecting|anticipating|hoping|wishing|wanting|desiring|craving|longing|yearning|missing|remembering|forgetting|recalling|reminding|mentioning|noting|observing|commenting|remarking|stating|declaring|announcing|proclaiming|revealing|disclosing|exposing|hiding|concealing|covering|uncovering|discovering|finding|locating|positioning|placing|situating|arranging|organizing|sorting|grouping|separating|dividing|combining|mixing|blending|merging|joining|connecting|linking|attaching|detaching|fastening|loosening|tightening|securing|protecting|defending|guarding|watching|monitoring|supervising|overseeing|managing|controlling|regulating|adjusting|modifying|changing|altering|transforming|converting|turning|becoming|remaining|staying|continuing|persisting|lasting|enduring|surviving|living|existing|being|happening|occurring|taking|place|event|situation|condition|state|status|position|location|place|spot|area|region|zone|district|neighborhood|community|society|group|team|family|clan|tribe|nation|country|world|universe|reality|existence|life|death|birth|beginning|end|time|moment|instant|second|minute|hour|day|week|month|year|decade|century|millennium|past|present|future|history|tradition|custom|culture|civilization|language|word|sentence|phrase|expression|term|name|title|label|tag|mark|sign|symbol|letter|number|digit|figure|amount|quantity|size|measurement|distance|length|width|height|depth|weight|mass|volume|capacity|space|room|area|surface|texture|material|substance|element|compound|mixture|solution|liquid|solid|gas|plasma|energy|power|force|strength|pressure|tension|stress|strain|effort|work|labor|job|task|duty|responsibility|obligation|commitment|promise|agreement|contract|deal|bargain|trade|exchange|transaction|business|commerce|economy|money|currency|coin|bill|payment|price|cost|value|worth|wealth|fortune|treasure|possession|property|asset|resource|tool|instrument|device|machine|equipment|apparatus|system|method|technique|procedure|process|way|manner|style|approach|strategy|plan|scheme|design|pattern|model|example|sample|specimen|case|instance|situation|circumstance|condition|state|status|position|level|degree|extent|amount|quantity|number|count|total|sum|average|mean|median|mode|range|minimum|maximum|limit|boundary|border|edge|margin|frame|outline|shape|form|structure|construction|building|architecture|design|appearance|look|aspect|feature|characteristic|trait|quality|property|attribute|nature|character|personality|behavior|conduct|action|activity|movement|motion|gesture|expression|face|head|eye|ear|nose|mouth|tooth|tongue|lip|cheek|chin|jaw|neck|shoulder|arm|hand|finger|thumb|nail|chest|breast|back|spine|stomach|belly|waist|hip|leg|foot|toe|tail|fur|hair|skin|hide|paw|claw|whisker|muscle|bone|blood|heart|lung|brain|nerve|organ|body|flesh|meat|fat|marrow|cartilage|tendon|ligament|joint|socket|wound|injury|cut|scratch|bite|bruise|burn|scar|mark|spot|stripe|patch|color|shade|hue|tint|tone|brightness|darkness|lightness|shadow|reflection|image|picture|drawing|painting|art|craft|skill|ability|talent|gift|power|capacity|capability|potential|opportunity|chance|possibility|probability|luck|fortune|fate|destiny|future|dream|vision|hope|wish|desire|want|need|requirement|necessity|demand|request|order|command|instruction|direction|guidance|advice|suggestion|recommendation|proposal|idea|thought|concept|notion|belief|opinion|view|perspective|point|aspect|angle|side|part|piece|bit|fragment|portion|section|segment|chapter|page|line|paragraph|sentence|word|letter|sound|noise|voice|tone|pitch|volume|loudness|silence|quiet|peace|calm|serenity|tranquility|harmony|balance|stability|security|safety|danger|risk|threat|warning|alarm|signal|message|news|information|knowledge|wisdom|intelligence|understanding|comprehension|awareness|consciousness|memory|experience|skill|expertise|talent|ability|gift|strength|weakness|advantage|disadvantage|benefit|profit|gain|loss|success|failure|victory|defeat|win|triumph|achievement|accomplishment|goal|objective|target|aim|purpose|reason|cause|effect|result|consequence|outcome|conclusion|end|finish|completion|beginning|start|origin|source|root|foundation|basis|ground|floor|ceiling|roof|wall|door|window|entrance|exit|opening|hole|gap|space|room|chamber|hall|corridor|passage|tunnel|bridge|road|street|path|trail|track|route|way|direction|destination|journey|trip|travel|adventure|expedition|exploration|discovery|finding|result|answer|solution|problem|question|issue|matter|subject|topic|theme|idea|concept|theory|hypothesis|assumption|fact|truth|reality|fiction|story|tale|legend|myth|fairy|fantasy|dream|nightmare|vision|hallucination|illusion|delusion|mistake|error|fault|flaw|defect|imperfection|perfection|excellence|goodness|badness|evil|wickedness|sin|crime|guilt|innocence|justice|injustice|fairness|unfairness|equality|inequality|freedom|slavery|liberty|independence|dependence|autonomy|control|power|authority|leadership|command|order|chaos|disorder|confusion|clarity|simplicity|complexity|difficulty|easiness|challenge|obstacle|barrier|problem|trouble|hardship|suffering|pain|pleasure|joy|happiness|sadness|sorrow|grief|mourning|celebration|festival|party|gathering|meeting|conference|assembly|council|committee|group|team|crew|staff|personnel|employee|worker|laborer|servant|slave|master|owner|ruler|leader|chief|captain|commander|general|soldier|warrior|fighter|hunter|gatherer|farmer|merchant|trader|craftsman|artist|musician|singer|dancer|actor|performer|entertainer|storyteller|teacher|student|pupil|apprentice|master|expert|professional|amateur|beginner|novice|veteran|elder|senior|junior|child|adult|baby|infant|toddler|youth|teenager|adolescent|grown-up|parent|mother|father|son|daughter|brother|sister|cousin|uncle|aunt|nephew|niece|grandfather|grandmother|grandchild|grandson|granddaughter|ancestor|descendant|relative|family|kin|clan|tribe|species|breed|race|ethnicity|nationality|citizenship|culture|tradition|custom|ritual|ceremony|celebration|festival|holiday|vacation|break|rest|relaxation|recreation|entertainment|amusement|fun|enjoyment|pleasure|satisfaction|contentment|happiness|joy|bliss|ecstasy|excitement|thrill|adventure|experience|memory|moment|time|period|era|age|generation|lifetime|eternity|forever|always|never|sometimes|occasionally|rarely|seldom|often|frequently|usually|generally|typically|normally|commonly|regularly|consistently|constantly|continuously|perpetually|permanently|temporarily|briefly|shortly|quickly|rapidly|swiftly|speedily|fast|slow|slowly|gradually|steadily|smoothly|roughly|harshly|gently|softly|quietly|silently|loudly|noisily|clearly|obviously|evidently|apparently|seemingly|presumably|supposedly|allegedly|reportedly|certainly|definitely|absolutely|positively|surely|undoubtedly|probably|likely|possibly|perhaps|maybe|potentially|theoretically|practically|realistically|logically|reasonably|sensibly|wisely|foolishly|stupidly|cleverly|intelligently|brilliantly|expertly|skillfully|carefully|cautiously|recklessly|carelessly|accidentally|intentionally|deliberately|purposely|consciously|unconsciously|automatically|manually|naturally|artificially|synthetically|genuinely|authentically|truly|really|actually|literally|figuratively|metaphorically|symbolically|ironically|sarcastically|humorously|seriously|solemnly|formally|informally|officially|unofficially|legally|illegally|rightfully|wrongfully|justly|unjustly|fairly|unfairly|equally|unequally|evenly|unevenly|proportionally|disproportionally|appropriately|inappropriately|suitably|unsuitably|properly|improperly|correctly|incorrectly|accurately|inaccurately|precisely|imprecisely|exactly|approximately|roughly|closely|loosely|tightly|firmly|securely|safely|dangerously|riskily|cautiously|boldly|bravely|courageously|fearlessly|cowardly|timidly|shyly|confidently|proudly|humbly|modestly|arrogantly|smugly|selfishly|generously|kindly|cruelly|meanly|nicely|pleasantly|unpleasantly|agreeably|disagreeably|favorably|unfavorably|positively|negatively|optimistically|pessimistically|hopefully|hopelessly|cheerfully|sadly|happily|unhappily|joyfully|sorrowfully|excitedly|calmly|peacefully|angrily|furiously|irritably|patiently|impatiently|tolerantly|intolerantly|understandingly|misunderstandingly|sympathetically|unsympathetically|compassionately|coldly|warmly|lovingly|hatefully|affectionately|hostilely|friendly|unfriendly|politely|rudely|respectfully|disrespectfully|honorably|dishonorably|nobly|ignobly|dignifiedly|undignifiedly|gracefully|ungracefully|elegantly|inelegantly|beautifully|uglily|attractively|unattractively|appealingly|unappealingly|charmingly|uncharmingly|pleasingly|displeasingly|satisfyingly|unsatisfyingly|successfully|unsuccessfully|victoriously|defeatedly|triumphantly|miserably|gloriously|shamefully|proudly|ashamedly|confidently|uncertainly|surely|doubtfully|trustingly|suspiciously|believingly|disbelievingly|hopefully|despairingly|optimistically|pessimistically|positively|negatively|constructively|destructively|creatively|uncreatively|imaginatively|unimaginatively|originally|unoriginally|innovatively|traditionally|conventionally|unconventionally|normally|abnormally|naturally|unnaturally|typically|atypically|usually|unusually|commonly|uncommonly|frequently|infrequently|regularly|irregularly|consistently|inconsistently|reliably|unreliably|dependably|undependably|predictably|unpredictably|expectedly|unexpectedly|surprisingly|unsurprisingly|amazingly|unimpressively|remarkably|unremarkably|notably|unnotably|significantly|insignificantly|importantly|unimportantly|meaningfully|meaninglessly|purposefully|purposelessly|intentionally|unintentionally|deliberately|accidentally|consciously|unconsciously|voluntarily|involuntarily|willingly|unwillingly|eagerly|reluctantly|enthusiastically|unenthusiastically|passionately|dispassionately|emotionally|unemotionally|rationally|irrationally|logically|illogically|reasonably|unreasonably|sensibly|foolishly|wisely|unwisely|intelligently|unintelligently|cleverly|stupidly|brilliantly|dully|expertly|amateurishly|skillfully|clumsily|carefully|carelessly|cautiously|recklessly|thoughtfully|thoughtlessly|considerately|inconsiderately|tactfully|tactlessly|diplomatically|undiplomatically|sensitively|insensitively|gently|harshly|kindly|unkindly|compassionately|uncompassionately|sympathetically|unsympathetically|understandingly|misunderstandingly|forgivingly|unforgivingly|tolerantly|intolerantly|patiently|impatiently|calmly|excitedly|peacefully|violently|quietly|loudly|silently|noisily|softly|harshly|smoothly|roughly|steadily|unsteadily|firmly|loosely|tightly|slackly|securely|insecurely|safely|dangerously|comfortably|uncomfortably|easily|difficultly|simply|complexly|clearly|unclearly|obviously|unobviously|evidently|unevidently|apparently|unapparently|plainly|obscurely|distinctly|indistinctly|sharply|blurrily|vividly|dimly|brightly|darkly|lightly|heavily|weightlessly|weightily|quickly|slowly|rapidly|gradually|swiftly|leisurely|speedily|sluggishly|hastily|deliberately|hurriedly|patiently|suddenly|gradually|immediately|eventually|instantly|slowly|promptly|tardily|punctually|belatedly|early|late|soon|eventually|presently|currently|now|then|later|earlier|before|after|previously|subsequently|formerly|lately|recently|newly|freshly|originally|initially|finally|ultimately|eventually|permanently|temporarily|briefly|shortly|momentarily|instantly|immediately|presently|currently|nowadays|today|tomorrow|yesterday|tonight|this morning|this afternoon|this evening|last night|next week|last month|next year|every day|all the time|most of the time|some of the time|none of the time|at times|from time to time|once in a while|hardly ever|almost never|very often|quite often|not very often|not at all|completely|totally|entirely|fully|wholly|partially|partly|somewhat|rather|quite|very|extremely|incredibly|amazingly|surprisingly|remarkably|notably|significantly|considerably|substantially|greatly|highly|deeply|intensely|strongly|powerfully|mightily|tremendously|enormously|hugely|vastly|immensely|massively|monumentally|colossally|gigantically|astronomically|infinitely|eternally|endlessly|limitlessly|boundlessly|measurelessly|countless|numberless|innumerable|incalculable|unfathomable|incomprehensible|unimaginable|inconceivable|unthinkable|impossible|improbable|unlikely|doubtful|questionable|dubious|uncertain|unsure|unclear|vague|ambiguous|confusing|puzzling|mystifying|perplexing|bewildering|baffling|confounding|disconcerting|disturbing|troubling|worrying|concerning|alarming|frightening|scary|terrifying|horrifying|shocking|stunning|astonishing|amazing|incredible|unbelievable|fantastic|marvelous|wonderful|excellent|outstanding|exceptional|remarkable|extraordinary|magnificent|splendid|superb|brilliant|perfect|flawless|ideal|supreme|ultimate|absolute|complete|total|entire|full|whole|comprehensive|thorough|extensive|broad|wide|narrow|thin|thick|fat|slim|slender|lean|skinny|plump|chubby|round|square|rectangular|triangular|circular|oval|curved|straight|crooked|bent|twisted|coiled|spiral|wavy|flat|smooth|rough|bumpy|uneven|jagged|sharp|pointed|blunt|dull|soft|hard|firm|solid|liquid|gaseous|hot|cold|warm|cool|lukewarm|freezing|boiling|burning|scorching|sizzling|steaming|smoking|smoldering|glowing|shining|gleaming|glittering|sparkling|twinkling|flickering|flashing|blazing|bright|brilliant|radiant|luminous|illuminated|lit|lighted|dark|dim|faint|pale|light|heavy|weighty|massive|huge|enormous|gigantic|colossal|tiny|small|little|miniature|microscopic|invisible|visible|apparent|obvious|evident|clear|distinct|vague|blurry|fuzzy|sharp|crisp|vivid|dull|faded|bright|colorful|vibrant|bland|plain|simple|complex|complicated|intricate|elaborate|fancy|ornate|decorative|plain|bare|naked|clothed|dressed|covered|uncovered|hidden|revealed|exposed|concealed|secret|open|closed|locked|unlocked|free|trapped|bound|loose|tight|slack|tense|relaxed|stiff|flexible|rigid|soft|hard|smooth|rough|silky|coarse|fine|thick|thin|dense|sparse|crowded|empty|full|vacant|occupied|busy|idle|active|passive|moving|still|stationary|mobile|fixed|permanent|temporary|lasting|brief|short|long|tall|high|low|deep|shallow|wide|narrow|broad|tight|loose|close|far|near|distant|remote|local|foreign|domestic|wild|tame|domestic|civilized|primitive|modern|ancient|old|new|fresh|stale|rotten|spoiled|pure|contaminated|clean|dirty|tidy|messy|neat|sloppy|organized|disorganized|orderly|chaotic|systematic|random|regular|irregular|normal|abnormal|typical|unusual|common|rare|frequent|occasional|constant|variable|steady|unsteady|stable|unstable|secure|insecure|safe|dangerous|harmless|harmful|beneficial|detrimental|helpful|unhelpful|useful|useless|valuable|worthless|precious|cheap|expensive|affordable|costly|free|bound|independent|dependent|related|unrelated|connected|disconnected|linked|separate|together|apart|united|divided|combined|split|joined|broken|whole|complete|incomplete|finished|unfinished|done|undone|ready|unready|prepared|unprepared|planned|unplanned|organized|disorganized|arranged|unarranged|sorted|unsorted|ordered|disordered|systematic|unsystematic|methodical|unmethodical|logical|illogical|rational|irrational|reasonable|unreasonable|sensible|nonsensical|practical|impractical|realistic|unrealistic|possible|impossible|probable|improbable|likely|unlikely|certain|uncertain|sure|unsure|definite|indefinite|specific|general|particular|universal|individual|collective|personal|public|private|secret|open|hidden|visible|invisible|apparent|unapparent|obvious|unobvious|clear|unclear|plain|obscure|simple|complex|easy|difficult|hard|soft|tough|gentle|harsh|mild|severe|extreme|moderate|intense|weak|strong|powerful|feeble|robust|frail|healthy|sick|well|ill|good|bad|excellent|poor|superior|inferior|better|worse|best|worst|first|last|initial|final|beginning|end|start|finish|early|late|prompt|tardy|quick|slow|fast|sluggish|rapid|gradual|sudden|immediate|delayed|instant|prolonged|brief|extended|short|long|temporary|permanent|lasting|fleeting|momentary|eternal|endless|infinite|limited|unlimited|restricted|unrestricted|confined|free|bound|loose|tight|firm|secure|insecure|stable|unstable|balanced|unbalanced|level|uneven|straight|crooked|direct|indirect|forward|backward|upward|downward|inward|outward|inside|outside|internal|external|inner|outer|central|peripheral|middle|edge|top|bottom|front|back|left|right|side|center|corner|angle|point|line|curve|circle|square|triangle|shape|form|structure|pattern|design|model|style|type|kind|sort|variety|category|class|group|set|collection|series|sequence|order|arrangement|organization|system|method|process|procedure|technique|approach|way|manner|mode|means|instrument|tool|device|machine|equipment|apparatus|facility|resource|material|substance|element|component|part|piece|section|segment|portion|fraction|percentage|proportion|ratio|rate|speed|pace|rhythm|beat|pulse|frequency|wavelength|amplitude|volume|capacity|size|dimension|measurement|length|width|height|depth|thickness|distance|space|area|surface|perimeter|circumference|diameter|radius|angle|degree|temperature|pressure|density|weight|mass|force|energy|power|strength|intensity|magnitude|quantity|amount|number|count|total|sum|average|mean|median|mode|range|maximum|minimum|limit|boundary|border|edge|margin|frame|outline|profile|silhouette|shadow|reflection|image|picture|photograph|drawing|painting|sketch|diagram|map|chart|graph|table|list|index|catalog|directory|guide|manual|handbook|textbook|book|magazine|newspaper|journal|article|story|tale|report|account|record|document|file|folder|portfolio|collection|archive|library|database|system|network|connection|link|relationship|association|partnership|alliance|union|coalition|federation|confederation|organization|institution|establishment|company|corporation|business|enterprise|firm|agency|office|bureau|department|division|section|unit|group|team|crew|staff|personnel|force|army|navy|air force|marines|police|fire department|hospital|school|college|university|church|temple|mosque|synagogue|cathedral|chapel|monastery|convent|palace|castle|mansion|house|home|residence|dwelling|building|structure|construction|architecture|design|plan|blueprint|scheme|project|program|system|method|procedure|process|technique|approach|strategy|tactic|plan|scheme|plot|conspiracy|secret|mystery|puzzle|riddle|problem|question|issue|matter|subject|topic|theme|idea|concept|notion|theory|hypothesis|principle|rule|law|regulation|policy|standard|criterion|measure|test|examination|inspection|investigation|research|study|analysis|evaluation|assessment|judgment|decision|choice|selection|option|alternative|possibility|opportunity|chance|luck|fortune|fate|destiny|future|past|present|history|tradition|culture|civilization|society|community|population|people|person|individual|human|being|creature|animal|plant|organism|life|existence|reality|world|universe|cosmos|space|time|eternity|infinity|nothing|something|everything|anything|somewhere|nowhere|everywhere|anywhere|here|there|where|when|how|why|what|who|which|whose|whom|whatever|whenever|wherever|however|whichever|whoever|whomever|although|though|even though|despite|in spite of|because|since|as|for|due to|owing to|thanks to|according to|regarding|concerning|about|of|from|to|for|with|without|by|through|across|over|under|above|below|beside|next to|near|far from|in front of|behind|between|among|within|inside|outside|beyond|before|after|during|while|until|since|ago|already|yet|still|just|only|even|also|too|as well|besides|moreover|furthermore|however|nevertheless|nonetheless|therefore|thus|hence|consequently|accordingly|so|then|otherwise|instead|rather|alternatively|on the other hand|in contrast|in comparison|similarly|likewise|equally|as|like|unlike|different from|similar to|the same as|compared to|in relation to|with regard to|with respect to|in terms of|as far as|as long as|as soon as|as well as|as much as|as many as|as good as|as bad as|as big as|as small as|as old as|as young as|as new as|as fresh as|as clean as|as dirty as|as hot as|as cold as|as warm as|as cool as|as bright as|as dark as|as light as|as heavy as|as fast as|as slow as|as quick as|as careful as|as careless as|as happy as|as sad as|as excited as|as calm as|as angry as|as peaceful as|as friendly as|as hostile as|as kind as|as cruel as|as generous as|as selfish as|as honest as|as dishonest as|as wise as|as foolish as|as clever as|as stupid as|as smart as|as dumb as|as beautiful as|as ugly as|as handsome as|as pretty as|as attractive as|as unattractive as|as charming as|as boring as|as interesting as|as entertaining as|as amusing as|as funny as|as serious as|as playful as|as shy as|as confident as|as brave as|as cowardly as|as strong as|as weak as|as powerful as|as gentle as|as rough as|as soft as|as hard as|as smooth as|as bumpy as|as sharp as|as dull as|as sweet as|as bitter as|as sour as|as salty as|as spicy as|as tasty as|as delicious as|as disgusting as)\b',
        ]
        
        # Dictionnaire complet de traductions français
        self.translations = {
            # Mots de base
            "finds": "trouve",
            "decides": "décide",
            "catches": "attrape", 
            "misses": "rate",
            "approaches": "s'approche de",
            "sees": "voit",
            "comes": "vient",
            "brings": "apporte",
            "joins": "rejoint",
            "leaves": "laisse/part",
            "thanks": "remercie",
            "promises": "promet",
            "convinces": "convainc",
            "scents": "sent",
            "confronts": "confronte",
            "relents": "cède",
            "allowed": "autorisé(e)",
            "interest": "intérêt",
            "joining": "rejoindre",
            
            # Créatures et objets
            "loner": "solitaire",
            "kittypet": "chat domestique",
            "warrior": "guerrier/guerrière", 
            "medicine": "guérisseur/guérisseuse",
            "cat": "chat",
            "territory": "territoire",
            "borders": "frontières",
            "camp": "camp",
            "prey": "proie",
            "turtle": "tortue",
            "rabbit": "lapin",
            "mouse": "souris",
            "bird": "oiseau",
            "fish": "poisson",
            "lizard": "lézard",
            "snake": "serpent",
            "frog": "grenouille",
            "crab": "crabe",
            "deer": "cerf",
            "elk": "élan",
            "squirrel": "écureuil",
            "vole": "campagnol",
            "shrew": "musaraigne",
            "mole": "taupe",
            "bat": "chauve-souris",
            "owl": "hibou",
            "hawk": "faucon",
            "eagle": "aigle",
            "falcon": "faucon pèlerin",
            "raven": "corbeau",
            "crow": "corneille",
            "jay": "geai",
            "robin": "rouge-gorge",
            "sparrow": "moineau",
            "wren": "troglodyte",
            "finch": "pinson",
            
            # Environnement
            "forest": "forêt",
            "woods": "bois",
            "meadow": "prairie",
            "field": "champ",
            "plain": "plaine",
            "desert": "désert", 
            "beach": "plage",
            "shore": "rivage",
            "cliff": "falaise",
            "ledge": "rebord",
            "slope": "pente",
            "peak": "pic",
            "summit": "sommet",
            "valley": "vallée",
            "ravine": "ravin",
            "gorge": "gorge",
            "canyon": "canyon",
            "bridge": "pont",
            "log": "rondin",
            "fallen": "tombé(e)",
            "dead": "mort(e)",
            "wounded": "blessé(e)",
            "injured": "blessé(e)",
            "sick": "malade",
            "healthy": "en bonne santé",
            
            # Articles et prépositions
            "the": "le/la/les",
            "and": "et",
            "of": "de",
            "with": "avec", 
            "in": "dans",
            "on": "sur",
            "at": "à",
            "to": "à/vers",
            "for": "pour",
            "from": "de/depuis",
            "by": "par",
            "is": "est",
            "are": "sont",
            "was": "était",
            "were": "étaient",
            "have": "avoir",
            "has": "a",
            "had": "avait",
            "will": "va",
            "would": "voudrait",
            "could": "pourrait",
            "should": "devrait",
            "can": "peut",
            "may": "peut",
            "might": "pourrait",
            "must": "doit",
            
            # Expressions courantes
            "comes across": "rencontre",
            "decides to": "décide de",
            "looks for": "cherche",
            "other prey": "d'autres proies", 
            "catches the": "attrape le/la",
            "misses the": "rate le/la",
            "approaches the": "s'approche du/de la",
            "finds a": "trouve un/une",
            "sees some": "voit quelques",
            "brings back": "ramène",
            "joins the Clan": "rejoint le Clan",
            "thanks them": "les remercie",
            "promises to": "promet de",
            "repay them": "les rembourser",
            "being the best": "être le/la meilleur(e)",
            "warrior they can": "guerrier(ère) possible",
            "leaves alone": "laisse tranquille",
            "scents a": "sent un/une",
            "on the territory": "sur le territoire",
            "confront the": "confronte le/la", 
            "quickly surrenders": "se rend rapidement",
            "begs for": "supplie pour",
            "shelter": "un abri",
            "isn't worth": "ne vaut pas",
            "their time": "leur temps",
            "is allowed to": "est autorisé(e) à",
            "bringing along": "amenant avec",
            "litter of": "portée de",
            "hungry kits": "chatons affamés",
            "wounded cat": "chat blessé",
            "near the": "près du/de la",
            "Thunderpath": "Chemin du Tonnerre",
            "signs of life": "signes de vie",
            "some hesitation": "quelques hésitations",
            "so that they": "pour qu'ils/elles",
            "can be treated": "puissent être soigné(e)s",
            "by the": "par le/la",
            "medicine cat": "guérisseur/guérisseuse",
            "profusely": "profusément",
            "already hunting": "chasse déjà",
            "with their": "avec leurs",
            "ancestors": "ancêtres",
            "makes a note": "prend note",
            "but it'll": "mais il faudra",
            "have to wait": "attendre",
            "till they're": "jusqu'à ce qu'ils/elles soient",
            "done with": "terminé(e)s avec",
            "this and": "ceci et",
            "back to camp": "de retour au camp",
            "falls over": "tombe sur",
            "hissing queen": "reine qui crache",
            "with surprise": "de surprise",
            "never letting": "ne jamais laisser",
            "herself be": "elle-même être",
            "taken": "prise",
            "grabs something": "attrape quelque chose",
            "and flees": "et s'enfuit",
            "regroups": "se regroupe",
            "distressed calls": "appels détressés",
            "other kittens": "autres chatons",
            "no guarantee": "aucune garantie",
            "still in": "toujours dans",
            "the area": "la zone",
            "ears perk up": "oreilles se dressent",
            "pick up": "capter",
            "their scent": "leur odeur",
            "basking on": "se prélassant sur",
            "Twoleg rubbish": "détritus de Bipède",
            "when they": "quand ils/elles",
            "spot": "aperçoivent",
            "jumps down": "saute",
            "trotting over": "trottant vers",
            "tail up": "queue en l'air",
            "happily touching": "touchant joyeusement",
            "noses": "museau à museau",
            "every heartbeat": "chaque battement de cœur",
            "spent with": "passé avec",
            "has been": "a été",
            "uncertain": "incertain",
            "new": "nouveau/nouvelle",
            "exciting": "excitant(e)",
            "as temporary": "aussi temporaire",
            "flower's bloom": "floraison d'une fleur",
            "isn't coming": "ne vient pas",
            "home with": "à la maison avec",
            "accepted that": "accepté cela",
            "can still": "peuvent encore",
            "see each other": "se voir",
            "as long as": "tant que",
            "lingers near": "traîne près",
            "borders": "frontières",
            "heart leaps": "cœur bondit",
            "drops with": "tombe à",
            "every single": "chaque",
            "visit": "visite",
            "each time": "à chaque fois",
            "gamble on": "pari sur",
            "hidden love": "amour caché",
            "still be there": "sera encore là",
            "stolen moment": "moment volé",
            "will fight for": "se battra pour",
            "please": "s'il vous plaît",
            "come back": "reviens",
            "stay": "reste",
            "sweetest times": "moments les plus doux",
            "last the": "durent le",
            "least long": "moins longtemps",
            "the thing is": "le fait est que",
            "can go with": "peut aller avec",
            "new medicine cat": "nouveau/nouvelle guérisseur/guérisseuse",
            "welcomed in": "accueilli(e) dans",
            "along with": "avec",
            
            # Expressions composées avec "La patrouille"
            "La patrouille comes across": "La patrouille rencontre",
            "La patrouille decides": "La patrouille décide",
            "La patrouille catches": "La patrouille attrape", 
            "La patrouille misses": "La patrouille rate",
            "La patrouille approaches": "La patrouille s'approche de",
            "La patrouille finds": "La patrouille trouve",
            "La patrouille sees": "La patrouille voit",
            "La patrouille convinces": "La patrouille convainc",
            "La patrouille relents": "La patrouille cède",
            "La patrouille scents": "La patrouille sent",
            "La patrouille confronts": "La patrouille confronte",
            "La patrouille immediately": "La patrouille immédiatement",
            "La patrouille stops": "La patrouille s'arrête",
            "La patrouille switches": "La patrouille change",
            "La patrouille tracking": "La patrouille traque",
            "La patrouille drag": "La patrouille traîne"
        }
        
        # Patterns pour préserver les codes du jeu
        self.game_code_pattern = r'\{[^}]+\}'
        self.variable_pattern = r'\b(p_l|r_c|s_c|n_c:\d+|c_n)\b'

    def detect_mixed_language(self, text: str) -> bool:
        """Détecte si un texte contient un mélange français-anglais"""
        if not isinstance(text, str):
            return False
            
        # Vérifie les patterns de mélange
        for pattern in self.mixed_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return True
        return False

    def preserve_game_codes(self, text: str) -> Tuple[str, Dict[str, str]]:
        """Préserve les codes du jeu en les remplaçant par des placeholders"""
        placeholders = {}
        counter = 0
        
        # Préserver les codes entre accolades
        def replace_code(match):
            nonlocal counter
            placeholder = f"__GAME_CODE_{counter}__"
            placeholders[placeholder] = match.group(0)
            counter += 1
            return placeholder
        
        # Préserver les variables
        def replace_var(match):
            nonlocal counter  
            placeholder = f"__GAME_VAR_{counter}__"
            placeholders[placeholder] = match.group(0)
            counter += 1
            return placeholder
            
        preserved_text = re.sub(self.game_code_pattern, replace_code, text)
        preserved_text = re.sub(self.variable_pattern, replace_var, preserved_text)
        
        return preserved_text, placeholders

    def restore_game_codes(self, text: str, placeholders: Dict[str, str]) -> str:
        """Restaure les codes du jeu à partir des placeholders"""
        for placeholder, original in placeholders.items():
            text = text.replace(placeholder, original)
        return text

    def translate_to_pure_french(self, text: str) -> str:
        """Traduit un texte en français pur en remplaçant tout l'anglais"""
        if not isinstance(text, str) or not text.strip():
            return text
            
        # Préserver les codes du jeu
        preserved_text, placeholders = self.preserve_game_codes(text)
        
        # Appliquer toutes les traductions
        translated = preserved_text
        
        # Appliquer les traductions par ordre de longueur décroissante 
        # pour éviter les remplacements partiels
        sorted_translations = sorted(self.translations.items(), 
                                   key=lambda x: len(x[0]), reverse=True)
        
        for english, french in sorted_translations:
            # Remplacements avec word boundaries pour éviter les remplacements partiels
            pattern = r'\b' + re.escape(english) + r'\b'
            translated = re.sub(pattern, french, translated, flags=re.IGNORECASE)
        
        # Corrections finales pour nettoyer les restes d'anglais
        final_corrections = [
            # Mots anglais courants non couverts
            (r'\bwho\b', 'qui'),
            (r'\bwhat\b', 'quoi/que'),
            (r'\bwhere\b', 'où'),
            (r'\bwhen\b', 'quand'),
            (r'\bwhy\b', 'pourquoi'),
            (r'\bhow\b', 'comment'),
            (r'\bwhich\b', 'lequel/laquelle'),
            (r'\bwhose\b', 'dont'),
            (r'\bwhom\b', 'que'),
            (r'\bthat\b', 'que/qui/cela'),
            (r'\bthis\b', 'ce/cette/ceci'),
            (r'\bthese\b', 'ces'),
            (r'\bthose\b', 'ces/ceux'),
            (r'\bhere\b', 'ici'),
            (r'\bthere\b', 'là'),
            (r'\bnow\b', 'maintenant'),
            (r'\bthen\b', 'alors/puis'),
            (r'\btoday\b', 'aujourd\'hui'),
            (r'\btomorrow\b', 'demain'),
            (r'\byesterday\b', 'hier'),
            (r'\byes\b', 'oui'),
            (r'\bno\b', 'non'),
            (r'\bmaybe\b', 'peut-être'),
            (r'\bperhaps\b', 'peut-être'),
            (r'\bprobably\b', 'probablement'),
            (r'\bcertainly\b', 'certainement'),
            (r'\babsolutely\b', 'absolument'),
            (r'\bexactly\b', 'exactement'),
            (r'\balmost\b', 'presque'),
            (r'\bnearly\b', 'presque'),
            (r'\bquite\b', 'assez'),
            (r'\bvery\b', 'très'),
            (r'\bso\b', 'si/tellement'),
            (r'\btoo\b', 'trop/aussi'),
            (r'\balso\b', 'aussi'),
            (r'\beven\b', 'même'),
            (r'\bstill\b', 'encore'),
            (r'\bjust\b', 'juste'),
            (r'\bonly\b', 'seulement'),
            (r'\balways\b', 'toujours'),
            (r'\bnever\b', 'jamais'),
            (r'\bsometimes\b', 'parfois'),
            (r'\boften\b', 'souvent'),
            (r'\busually\b', 'habituellement'),
            (r'\bnormally\b', 'normalement'),
            (r'\bgenerally\b', 'généralement'),
            (r'\btypically\b', 'typiquement'),
            (r'\bfrequently\b', 'fréquemment'),
            (r'\boccasionally\b', 'occasionnellement'),
            (r'\brarely\b', 'rarement'),
            (r'\bseldom\b', 'rarement'),
            (r'\bhardly\b', 'à peine'),
            (r'\bbarely\b', 'à peine'),
            (r'\bscarcely\b', 'à peine'),
            (r'\bfairly\b', 'assez'),
            (r'\brather\b', 'plutôt'),
            (r'\bpretty\b', 'assez/joli(e)'),
            (r'\bquite\b', 'assez'),
            (r'\bextremely\b', 'extrêmement'),
            (r'\bincredibly\b', 'incroyablement'),
            (r'\bamazingly\b', 'étonnamment'),
            (r'\bsurprisingly\b', 'étonnamment'),
            (r'\bremarkably\b', 'remarquablement'),
            (r'\bparticularly\b', 'particulièrement'),
            (r'\bespecially\b', 'surtout'),
            (r'\bmostly\b', 'principalement'),
            (r'\bmainly\b', 'principalement'),
            (r'\bchiefly\b', 'principalement'),
            (r'\bprimarily\b', 'principalement'),
            (r'\blargely\b', 'largement'),
            (r'\bmostly\b', 'surtout'),
            (r'\bgenerally\b', 'généralement'),
            (r'\busually\b', 'habituellement'),
            (r'\btypically\b', 'typiquement'),
            (r'\bnormally\b', 'normalement'),
            (r'\bcommonly\b', 'communément'),
            (r'\bfrequently\b', 'fréquemment'),
            (r'\bregularly\b', 'régulièrement'),
            (r'\bconsistently\b', 'constamment'),
            (r'\bconstantly\b', 'constamment'),
            (r'\bcontinuously\b', 'continuellement'),
            (r'\bperpetually\b', 'perpétuellement'),
            (r'\bpermanently\b', 'définitivement'),
            (r'\btemporarily\b', 'temporairement'),
            (r'\bbriefly\b', 'brièvement'),
            (r'\bshortly\b', 'sous peu'),
            (r'\bquickly\b', 'rapidement'),
            (r'\brapidly\b', 'rapidement'),
            (r'\bswiftly\b', 'rapidement'),
            (r'\bspeedily\b', 'rapidement'),
            (r'\bfast\b', 'vite'),
            (r'\bslow\b', 'lent(e)'),
            (r'\bslowly\b', 'lentement'),
            (r'\bgradually\b', 'graduellement'),
            (r'\bsteadily\b', 'régulièrement'),
            (r'\bsmoothly\b', 'en douceur'),
            (r'\broughly\b', 'rudement'),
            (r'\bharshly\b', 'durement'),
            (r'\bgently\b', 'doucement'),
            (r'\bsoftly\b', 'doucement'),
            (r'\bquietly\b', 'silencieusement'),
            (r'\bsilently\b', 'silencieusement'),
            (r'\bloudly\b', 'fort/bruyamment'),
            (r'\bnoisily\b', 'bruyamment'),
            (r'\bclearly\b', 'clairement'),
            (r'\bobviously\b', 'évidemment'),
            (r'\bevidently\b', 'évidemment'),
            (r'\bapparently\b', 'apparemment'),
            (r'\bseemingly\b', 'apparemment'),
            (r'\bpresumably\b', 'probablement'),
            (r'\bsupposedly\b', 'soi-disant'),
            (r'\ballegedly\b', 'prétendument'),
            (r'\breportedly\b', 'selon les rapports'),
            (r'\bcertainly\b', 'certainement'),
            (r'\bdefinitely\b', 'définitivement'),
            (r'\babsolutely\b', 'absolument'),
            (r'\bpositively\b', 'positivement'),
            (r'\bsurely\b', 'sûrement'),
            (r'\bundoubtedly\b', 'sans aucun doute'),
            (r'\bunquestionably\b', 'incontestablement'),
            (r'\bprobably\b', 'probablement'),
            (r'\blikely\b', 'probablement'),
            (r'\bpossibly\b', 'possiblement'),
            (r'\bperhaps\b', 'peut-être'),
            (r'\bmaybe\b', 'peut-être'),
            (r'\bpotentially\b', 'potentiellement'),
            
            # Phrases complètes restantes
            (r'who is interested dans joining', 'qui est intéressé(e) à rejoindre'),
            (r'not à confront', 'de ne pas confronter'),
            (r'interested dans joining', 'intéressé(e) à rejoindre'),
            (r'à join', 'à rejoindre'),
            
            # Nettoyer les articles anglais restants
            (r'\ba\s+(\w+)', r'un(e) \1'),
            (r'\ban\s+(\w+)', r'un(e) \1'),
            
            # Corriger les structures grammaticales
            (r'decides not à', 'décide de ne pas'),
            (r'convinces .+ à join', lambda m: m.group(0).replace('convinces', 'convainc').replace('à join', 'de rejoindre')),
        ]
        
        for pattern, replacement in final_corrections:
            if callable(replacement):
                translated = re.sub(pattern, replacement, translated, flags=re.IGNORECASE)
            else:
                translated = re.sub(pattern, replacement, translated, flags=re.IGNORECASE)
        
        # Restaurer les codes du jeu
        final_text = self.restore_game_codes(translated, placeholders)
        
        return final_text

    def process_json_content(self, data: Any) -> Tuple[Any, bool]:
        """Traite récursivement le contenu JSON pour corriger les textes"""
        modified = False
        
        if isinstance(data, dict):
            for key, value in data.items():
                if key in ['text', 'intro_text', 'decline_text'] and isinstance(value, str):
                    if self.detect_mixed_language(value):
                        original = value
                        corrected = self.translate_to_pure_french(value)
                        if original != corrected:
                            data[key] = corrected
                            modified = True
                            self.stats['mixed_texts_found'] += 1
                            self.stats['mixed_texts_fixed'] += 1
                            
                            # Garder quelques exemples pour les statistiques
                            if len(self.stats['examples_before_after']) < 10:
                                self.stats['examples_before_after'].append({
                                    'before': original,
                                    'after': corrected
                                })
                else:
                    processed_value, value_modified = self.process_json_content(value)
                    if value_modified:
                        data[key] = processed_value
                        modified = True
                        
        elif isinstance(data, list):
            for i, item in enumerate(data):
                processed_item, item_modified = self.process_json_content(item)
                if item_modified:
                    data[i] = processed_item
                    modified = True
        
        return data, modified

    def process_file(self, file_path: Path) -> bool:
        """Traite un fichier JSON individual"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            processed_data, modified = self.process_json_content(data)
            
            if modified:
                # Sauvegarder avec une indentation propre
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(processed_data, f, ensure_ascii=False, indent=4)
                print(f"✅ Modifié: {file_path}")
                return True
            else:
                print(f"⚪ Aucun changement: {file_path}")
                return False
                
        except json.JSONDecodeError as e:
            print(f"❌ Erreur JSON dans {file_path}: {e}")
            return False
        except Exception as e:
            print(f"❌ Erreur dans {file_path}: {e}")
            return False

    def process_all_files(self):
        """Traite tous les fichiers dans le dossier patrols/"""
        print(f"🔍 Analyse du dossier: {self.patrols_dir}")
        
        json_files = list(self.patrols_dir.rglob("*.json"))
        print(f"📁 {len(json_files)} fichiers JSON trouvés")
        
        for file_path in json_files:
            self.stats['files_processed'] += 1
            if self.process_file(file_path):
                self.stats['files_modified'] += 1

    def print_statistics(self):
        """Affiche les statistiques finales"""
        print("\n" + "="*60)
        print("📊 STATISTIQUES FINALES VERSION 2.0")
        print("="*60)
        print(f"📁 Fichiers traités: {self.stats['files_processed']}")
        print(f"✏️  Fichiers modifiés: {self.stats['files_modified']}")
        print(f"🔍 Textes mélangés détectés: {self.stats['mixed_texts_found']}")
        print(f"✅ Textes mélangés corrigés: {self.stats['mixed_texts_fixed']}")
        print(f"📈 Taux de réussite: {(self.stats['mixed_texts_fixed']/max(1, self.stats['mixed_texts_found']))*100:.1f}%")
        
        if self.stats['examples_before_after']:
            print("\n🔥 EXEMPLES AVANT/APRÈS (V2.0):")
            print("-"*60)
            for i, example in enumerate(self.stats['examples_before_after'][:5], 1):
                print(f"\n{i}. AVANT:")
                print(f"   {example['before']}")
                print(f"   APRÈS:")
                print(f"   {example['after']}")

def main():
    patrols_dir = "/Users/eri1led/Perso/clangen/resources/lang/fr/patrols"
    
    if not os.path.exists(patrols_dir):
        print(f"❌ Erreur: Le dossier {patrols_dir} n'existe pas!")
        sys.exit(1)
    
    print("🚀 Démarrage de la correction VERSION 2.0 des traductions de patrouilles...")
    print("🎯 Objectif: Traduction COMPLÈTE en français pur")
    
    fixer = PatrolTranslationFixerV2(patrols_dir)
    fixer.process_all_files()
    fixer.print_statistics()
    
    print("\n✨ Correction VERSION 2.0 terminée!")

if __name__ == "__main__":
    main()