KEYWORDS="LLM"

STARTYEAR=2024
ENDYEAR=2025
NRESULTS=10
SORTBY='cit/year'
OUTPUT_DIR='./results'


mkdir -p $OUTPUT_DIR
sortgs  $KEYWORDS --startyear $STARTYEAR --endyear $ENDYEAR --nresults $NRESULTS --sortby $SORTBY --csvpath $OUTPUT_DIR


