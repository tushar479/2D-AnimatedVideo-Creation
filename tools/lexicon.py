# word -> must-see spec (OR with '|'). Used by mkneeds.py to draft a manifest from a script.
CHARS={'joseph':'joseph|josephP|josephK','jacob':'jacob|jacobM','esau':'esau','laban':'laban','leah':'leah','rachel':'rachel','judah':'judah','reuben':'reuben',
 'tamar':'tamar|tamarV','potiphar':'potiphar','pharaoh':'pharaoh','abimelech':'abimelech','isaac':'isaac|isaacA','rebekah':'rebekah','hagar':'hagar','ishmael':'ishmael',
 'abraham':'abraham','sarah':'sarah','angel':'angel','brothers':'chars>=2','brother':'chars>=2','servant':'servant','traders':'trader','trader':'trader','wife':'potiphW|leah|rachel|tamar'}
PROPS={'pit':'prop:hole','hole':'prop:hole','well':'prop:well','camels':'prop:camel','camel':'prop:camel','sheep':'prop:sheep','flock':'prop:sheep','flocks':'prop:lamb|prop:sheep',
 'lamb':'prop:lamb','goat':'prop:lamb|prop:sheep','cows':'prop:cow','cow':'prop:cow','silver':'prop:silver','coins':'prop:silver','cloak':'prop:coat','coat':'prop:coat',
 'robe':'prop:coat','wheat':'prop:wheat','sun':'prop:sun','moon':'prop:moon','stars':'prop:star','star':'prop:star','jar':'prop:jar|hold:jar|hold:jaroil','oil':'hold:jaroil|prop:jar',
 'bread':'prop:bread|hold:bread','bowl':'prop:bowl|hold:bowl','stew':'prop:bowl|hold:bowl','altar':'prop:altar','ladder':'prop:ladder','rod':'prop:rod','staff':'prop:rod',
 'ring':'hold:ring|prop:hoop','seal':'prop:hoop|hold:ring','idols':'prop:idol','donkey':'prop:donkey','river':'prop:river','rock':'prop:rock','stone':'prop:rock|prop:pillar',
 'pillar':'prop:pillar','baby':'hold:baby','cup':'hold:cup','tent':'prop:tent'}
VERBS={'bowed':'pose:bow','bowing':'pose:bow','bow':'pose:bow','knelt':'pose:sit','kneeled':'pose:sit','fell':'pose:fall','thrown':'pose:fall','collapsed':'pose:fall','handed':'arm:reach','gave':'arm:reach','give':'arm:reach','pointed':'arm:reach|arm:up','reached':'arm:reach','raised':'arm:up','lifted':'arm:up','prayed':'arm:up|pose:sit','slept':'pose:lying','asleep':'pose:lying','lay':'pose:lying','sat':'sit:1','sit':'sit:1','eat':'eating','ate':'eating','eating':'eating','drink':'hold:cup|eating','drank':'hold:cup|eating',}
