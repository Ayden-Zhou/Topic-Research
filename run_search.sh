KEYWORDS="LLM"

STARTYEAR=2024
ENDYEAR=2025
NRESULTES=200
SORTBY='citperyear'
GET_ABSTRACT=False
OUTPUT_FILE='./results/${KEYWORDS}_${STARTYEAR}_${ENDYEAR}.csv'

python search.py --keywords $KEYWORDS --startyear $STARTYEAR --endyear $ENDYEAR --nresults $NRESULTES --sortby $SORTBY --getabstract $GET_ABSTRACT --outputfile $OUTPUT_FILE


